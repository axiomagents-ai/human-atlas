import * as THREE from 'three';
import { OrbitControls } from 'three/addons/controls/OrbitControls.js';
import { GLTFLoader } from 'three/addons/loaders/GLTFLoader.js';
import { kneeMeshVisible, KNEE_COLOURS, DEFAULT_KNEE_TISSUES } from './knee.js';

export class AtlasViewer {
  constructor(container, { onPick, onOrientation, onReady, assets }) {
    this.container = container;
    this.callbacks = { onPick, onOrientation, onReady };
    this.assetManifest = assets;
    this.generation = 0;
    this.root = new THREE.Group();
    this.scene = new THREE.Scene();
    this.scene.add(this.root);
    this.camera = new THREE.PerspectiveCamera(32, 1, .001, 30);
    this.renderer = new THREE.WebGLRenderer({ antialias: true, alpha: true, powerPreference: 'low-power' });
    this.renderer.setPixelRatio(Math.min(window.devicePixelRatio || 1, 1.75));
    this.renderer.setClearColor(0x000000, 0);
    this.renderer.outputColorSpace = THREE.SRGBColorSpace;
    this.renderer.toneMapping = THREE.ACESFilmicToneMapping;
    this.renderer.toneMappingExposure = 1.2;
    this.renderer.localClippingEnabled = true;
    this.renderer.domElement.setAttribute('aria-hidden', 'true');
    container.prepend(this.renderer.domElement);
    this.scene.add(new THREE.HemisphereLight(0xffffff, 0x637655, 2.3));
    const key = new THREE.DirectionalLight(0xfff7e7, 3.0);
    key.position.set(-3, 4, 5); this.scene.add(key);
    const fill = new THREE.DirectionalLight(0xe4f2e6, 1.3);
    fill.position.set(3, 1, -3); this.scene.add(fill);
    const front = new THREE.DirectionalLight(0xffffff, .5);
    front.position.set(0, 0, 5);this.scene.add(front);
    this.controls = new OrbitControls(this.camera, this.renderer.domElement);
    this.controls.enableDamping = !window.matchMedia('(prefers-reduced-motion: reduce)').matches;
    this.controls.dampingFactor = .12;
    this.controls.screenSpacePanning = true;
    this.controls.minPolarAngle = .05;
    this.controls.maxPolarAngle = Math.PI - .05;
    this.controls.rotateSpeed = .7;
    this.controls.zoomSpeed = .8;
    this.controls.addEventListener('change', () => { this.requestRender(); this.reportOrientation(); });
    this.raycaster = new THREE.Raycaster();
    this.pointer = new THREE.Vector2();
    this.clippingPlane = new THREE.Plane(new THREE.Vector3(-1, 0, 0), 0);
    this.landmarkPin = new THREE.Mesh(new THREE.SphereGeometry(.0025,16,10),
      new THREE.MeshBasicMaterial({color:0xb85435,depthTest:false,depthWrite:false}));
    this.landmarkPin.renderOrder=100;
    this.landmarkPin.visible=false;
    this.scene.add(this.landmarkPin);
    this.renderer.domElement.addEventListener('pointerdown', e => {
      this.down = { x: e.clientX, y: e.clientY, pointer: e.pointerId };
    });
    this.renderer.domElement.addEventListener('pointerup', e => {
      if (!this.down || e.pointerId !== this.down.pointer || Math.hypot(e.clientX-this.down.x,e.clientY-this.down.y)>6) return;
      this.pick(e);
    });
    this.renderer.domElement.addEventListener('webglcontextlost', e => {
      e.preventDefault();
      this.container.dispatchEvent(new CustomEvent('atlas-error',{detail:'The graphics context was interrupted. Try reloading the view.'}));
    });
    this.resizeObserver = new ResizeObserver(() => this.resize());
    this.resizeObserver.observe(container);
    this.resize();
  }

  requestRender() {
    if (this.frame) return;
    this.frame = requestAnimationFrame(() => {
      this.frame = null;
      this.controls.update();
      this.renderer.render(this.scene, this.camera);
    });
  }

  resize() {
    const w = this.container.clientWidth, h = this.container.clientHeight;
    if (!w || !h) return;
    this.camera.aspect = w / h;
    this.camera.updateProjectionMatrix();
    this.renderer.setSize(w,h,false);
    this.requestRender();
  }

  disposeGroup(group) {
    group.traverse(o => {
      if (!o.isMesh) return;
      o.geometry.dispose();
      (Array.isArray(o.material)?o.material:[o.material]).forEach(m => m.dispose());
    });
  }

  async load({ body, layer, scene, tissues }) {
    const ticket=++this.generation;
    this.body=body;this.layer=layer;this.mode=scene;this.isolated=false;this.selected=null;
    this.tissues=tissues||DEFAULT_KNEE_TISSUES;
    this.cutaway=false;
    this.landmarkPin.visible=false;
    const started=performance.now();
    const filename=scene==='eye'?'eye-sample':scene==='lower-body'?'female-lower-body':scene==='bones'?'male-bones':scene==='knee'?'female-knee':`${body}-${layer}`;
    const loader=new GLTFLoader();
    const paths=[filename];
    if(scene==='body'&&body==='female'&&layer==='skeleton') paths.push('female-skin');
    const loaded=await Promise.allSettled(paths.map(p=>loader.loadAsync(`assets/${p}.glb`)));
    const failure=loaded.find(r=>r.status==='rejected');
    if(ticket!==this.generation || failure){
      loaded.forEach(r=>{if(r.status==='fulfilled')this.disposeGroup(r.value.scene);});
      if(failure)throw failure.reason;
      return false;
    }
    this.root.children.slice().forEach(g=>{this.root.remove(g);this.disposeGroup(g);});
    this.meshes=[];
    loaded.forEach((r,index)=>{
      const group=r.value.scene;
      group.traverse(o=>{
        if(!o.isMesh)return;
        const sourceId=o.userData.structure_id || o.geometry.userData?.structure_id || o.name;
        o.userData.atlasId=sourceId;
        o.userData.ghost=index>0;
        o.userData.context=sourceId==='context-skeleton';
        if(o.geometry.attributes.color&&!this.preserveSourceColor)o.geometry.deleteAttribute('color');
        const old=Array.isArray(o.material)?o.material:[o.material];old.forEach(m=>m.dispose());
        let color = layer==='skin'?0xc5b7a1:0xd8c7a7;
        if(scene==='knee')color=KNEE_COLOURS[o.userData.tissue]||color;
        if(scene==='eye') color={
          'eye-cornea':0xa7c9c5,'eye-sclera':0xe1ddd0,'eye-lens':0xacc6ba,
          'eye-retina':0xcba37d,'eye-iris':0x6e9484,'eye-choroid':0xb58272,
          'eye-ciliary-body':0x94786d
        }[sourceId]||0xd0bca2;
        const optical=scene==='eye'&&['eye-cornea','eye-lens'].includes(sourceId);
        o.material=new THREE.MeshStandardMaterial({color,roughness:optical?.3:.68,metalness:0,
          transparent:index>0||optical,opacity:index>0?.075:optical?.4:1,depthWrite:index===0&&!optical,side:THREE.DoubleSide});
        o.userData.baseColor=color;
        if(index===0&&!o.userData.context)this.meshes.push(o);
      });
      this.root.add(group);
    });
    this.root.position.set(0,0,0);
    this.root.updateMatrixWorld(true);
    let bounds=new THREE.Box3().setFromObject(this.root);
    const size=bounds.getSize(new THREE.Vector3());
    this.root.position.copy(bounds.getCenter(new THREE.Vector3()).negate());
    this.root.updateMatrixWorld(true);
    this.height=size.y;
    this.size=size;
    this.controls.minDistance=['eye','knee'].includes(scene)?.002:.06;
    this.controls.maxDistance=scene==='eye'?.5:8;
    if(scene==='eye')this.setCutaway(true);
    this.reset();
    const stats=this.assetManifest.filter(a=>paths.some(p=>a.file.endsWith(p+'.glb')));
    this.callbacks.onReady?.({milliseconds:performance.now()-started,triangles:stats.reduce((n,a)=>n+a.triangles,0),bytes:stats.reduce((n,a)=>n+a.bytes,0)});
    return true;
  }

  fitBox(box, direction=new THREE.Vector3(0,0,1), padding=1.25) {
    const size=box.getSize(new THREE.Vector3());
    const center=box.getCenter(new THREE.Vector3());
    const fov=THREE.MathUtils.degToRad(this.camera.fov);
    const distance=Math.max(size.y,size.x/Math.max(.3,this.camera.aspect)) / (2*Math.tan(fov/2))*padding + size.z*.6;
    this.controls.target.copy(center);
    this.camera.position.copy(center).add(direction.normalize().multiplyScalar(Math.max(distance,.015)));
    this.camera.near=this.mode==='eye'?.0001:.001;
    this.camera.updateProjectionMatrix();
    this.controls.update();this.requestRender();
  }

  reset() {
    this.isolated=false;
    this.applySelection();
    if(this.mode==='knee')this.frameKnee();
    else this.fitBox(new THREE.Box3().setFromObject(this.root),this.mode==='eye'?new THREE.Vector3(1.2,.2,2):new THREE.Vector3(0,0,1),1.18);
    this.reportOrientation();
  }

  orient(back=false) {
    const distance=this.camera.position.distanceTo(this.controls.target);
    this.camera.position.copy(this.controls.target).add(new THREE.Vector3(0,0,back?-distance:distance));
    this.controls.update();this.requestRender();this.reportOrientation();
  }

  reportOrientation() {
    const d=this.camera.position.clone().sub(this.controls.target).normalize();
    const label=d.z>.92?'ANTERIOR VIEW':d.z<-.92?'POSTERIOR VIEW':d.x>.92?'LEFT LATERAL VIEW':d.x<-.92?'RIGHT LATERAL VIEW':'OBLIQUE VIEW';
    this.callbacks.onOrientation?.(this.mode==='eye'?'ISOLATED LEFT EYE':this.mode==='knee'?(d.z>.92?'SOURCE-FRAME FRONT':d.z<-.92?'SOURCE-FRAME BACK':'SOURCE-FRAME OBLIQUE'):label);
  }

  zoom(factor) {
    const offset=this.camera.position.clone().sub(this.controls.target);
    offset.setLength(THREE.MathUtils.clamp(offset.length()*factor,this.controls.minDistance,this.controls.maxDistance));
    this.camera.position.copy(this.controls.target).add(offset);
    this.controls.update();this.requestRender();
  }

  select(id) { this.selected=id;this.applySelection(); }

  setTissues(tissues) { this.tissues=tissues;this.applySelection(); }

  frameKnee(all=false) {
    if(this.mode!=='knee')return;
    this.isolated=false;this.applySelection();
    const box=new THREE.Box3();
    this.meshes.filter(m=>all||['cartilage','meniscus'].includes(m.userData.tissue)).forEach(m=>box.expandByObject(m));
    if(!box.isEmpty())this.fitBox(box,new THREE.Vector3(0,0,1),all?1.18:1.9);
  }

  setLandmark(point,{focus=false}={}) {
    this.landmarkPin.visible=!!point&&this.mode==='lower-body';
    if(this.landmarkPin.visible){
      this.landmarkPin.position.fromArray(point.position).add(this.root.position);
      if(focus){
        const size=new THREE.Vector3(.09,.09,.09);
        this.fitBox(new THREE.Box3().setFromCenterAndSize(this.landmarkPin.position,size),
          this.camera.position.clone().sub(this.controls.target),1.3);
      }
    }
    this.requestRender();
  }

  applySelection() {
    this.root.traverse(o=>{
      if(!o.isMesh)return;
      const chosen=o.userData.atlasId===this.selected;
      o.visible=(!this.isolated||chosen)&&(this.mode!=='knee'||kneeMeshVisible(o.userData.tissue,this.tissues));
      if(o.userData.ghost&&this.isolated)o.visible=false;
      o.material.color.setHex(chosen?0x7ca898:o.userData.baseColor);
      o.material.emissive.setHex(chosen?0x224639:0x000000);
      o.material.emissiveIntensity=chosen?.16:0;
    });
    this.requestRender();
  }

  focus() {
    const selected=this.meshes.filter(m=>m.userData.atlasId===this.selected&&m.visible);
    if(!selected.length)return;
    const box=new THREE.Box3();selected.forEach(m=>box.expandByObject(m));
    this.fitBox(box,this.camera.position.clone().sub(this.controls.target),1.55);
  }

  isolate(value) { this.isolated=value;this.applySelection();if(value)this.focus();else this.reset(); }

  setCutaway(value) {
    this.cutaway=value;
    this.root.updateMatrixWorld(true);
    this.root.traverse(o=>{if(o.isMesh)o.material.clippingPlanes=value?[this.clippingPlane]:[];});
    this.requestRender();
  }

  pick(e) {
    const rect=this.renderer.domElement.getBoundingClientRect();
    this.pointer.set((e.clientX-rect.left)/rect.width*2-1,-(e.clientY-rect.top)/rect.height*2+1);
    this.raycaster.setFromCamera(this.pointer,this.camera);
    const hit=this.raycaster.intersectObjects(this.meshes,false).find(h=>h.object.visible&&(!this.cutaway||this.clippingPlane.distanceToPoint(h.point)>=0));
    if(hit)this.callbacks.onPick?.(hit.object.userData.atlasId);
  }
}

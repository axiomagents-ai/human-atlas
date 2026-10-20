import * as THREE from 'three';
import { AtlasViewer } from './viewer.js';
import { COLOURS, GROUPS } from './thigh-state.js';

// Reuse the existing camera, loader and disposal path. This separate regional
// page leaves whole-body and other donors' scenes unchanged.
export class ThighViewer extends AtlasViewer {
  constructor(container, options) {
    super(container, options);
    this.viewState={groups:[...GROUPS],hidden:[],selected:null};
  }
  async loadThigh(state) {
    this.viewState=state;
    const loaded=await super.load({body:'male',layer:'thigh',scene:'thigh'});
    if(!loaded)return false;
    this.meshes.forEach(m=>{m.userData.baseColor=COLOURS[m.userData.tissue_group];});
    this.setView(state);
    this.frameRegion();
    return true;
  }
  setView(state) {
    this.viewState=state;this.selected=state.selected;
    if(!this.selected)this.isolated=false;
    this.applySelection();
  }
  applySelection() {
    const value=this.viewState||{groups:GROUPS,hidden:[]};
    this.root.traverse(o=>{
      if(!o.isMesh)return;
      const chosen=o.userData.atlasId===this.selected;
      o.visible=value.groups.includes(o.userData.tissue_group)&&!value.hidden.includes(o.userData.atlasId)&&(!this.isolated||chosen);
      o.material.color.setHex(chosen?0x75a995:COLOURS[o.userData.tissue_group]||o.userData.baseColor);
      o.material.emissive.setHex(chosen?0x1b4336:0);
      o.material.emissiveIntensity=chosen?.14:0;
    });
    this.requestRender();
  }
  frameRegion(all=false) {
    if(!this.meshes?.length)return;
    const box=new THREE.Box3();
    this.meshes.filter(m=>all||['anterior','medial','posterior'].includes(m.userData.tissue_group)).forEach(m=>box.expandByObject(m));
    this.fitBox(box,new THREE.Vector3(0,0,1),1.2);
  }
  reset() { this.isolated=false;this.applySelection();this.frameRegion();this.reportOrientation(); }
  reportOrientation() {
    const d=this.camera.position.clone().sub(this.controls.target).normalize();
    this.callbacks.onOrientation?.(d.z>.92?'SOURCE-FRAME FRONT':d.z<-.92?'SOURCE-FRAME BACK':'SOURCE-FRAME OBLIQUE');
  }
}

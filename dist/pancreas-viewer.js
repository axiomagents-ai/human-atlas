import * as THREE from 'three';
import {AtlasViewer} from './viewer.js';
import {COLOURS,GROUPS} from './pancreas-state.js';
export class PancreasViewer extends AtlasViewer{
 constructor(container,options){super(container,options);this.viewState={reference:'female',groups:GROUPS,hidden:[]};}
 async loadPancreas(state){this.viewState=state;const loaded=await super.load({body:state.reference,layer:'pancreas',scene:'pancreas'});if(!loaded)return false;this.controls.minDistance=.003;this.setView(state);this.frameStudy();return true;}
 setView(s){this.viewState=s;this.selected=s.selected;if(!this.selected)this.isolated=false;this.applySelection();}
 applySelection(){const s=this.viewState;this.root.traverse(m=>{if(!m.isMesh)return;const selected=m.userData.atlasId===this.selected;m.visible=m.userData.reference===s.reference&&s.groups.includes(m.userData.tissue_group)&&!s.hidden.includes(m.userData.atlasId)&&(!this.isolated||selected);m.material.color.setHex(selected?0x659981:({"UBERON:0001069":0xc5957d,"FMA:14517":0xa9b597,"UBERON:0001150":0xc8b180,"UBERON:0001151":0xa1b9b2,"UBERON:0010373":0xb59eaf}[m.userData.anatomy_role]||COLOURS.region));m.material.emissive.setHex(selected?0x193f32:0);m.material.emissiveIntensity=selected?.15:0;});this.requestRender();}
 frameStudy(all=false){const box=new THREE.Box3();this.meshes.filter(m=>all||m.visible).forEach(m=>box.expandByObject(m));if(box.isEmpty())this.meshes.forEach(m=>box.expandByObject(m));if(!box.isEmpty())this.fitBox(box,new THREE.Vector3(0,0,1),1.35);}
 reset(){this.isolated=false;this.applySelection();this.frameStudy();this.reportOrientation();}
 reportOrientation(){const d=this.camera.position.clone().sub(this.controls.target).normalize();this.callbacks.onOrientation?.(d.z>.92?'SOURCE-FRAME FRONT':d.z<-.92?'SOURCE-FRAME BACK':'SOURCE-FRAME OBLIQUE');}
 dispose(){this.generation++;if(this.frame)cancelAnimationFrame(this.frame);this.resizeObserver.disconnect();this.controls.dispose();this.disposeGroup(this.root);this.landmarkPin.geometry.dispose();this.landmarkPin.material.dispose();this.renderer.dispose();this.renderer.domElement.remove();}
}

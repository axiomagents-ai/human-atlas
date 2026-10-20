import * as THREE from 'three';
import {AtlasViewer} from './viewer.js';
import {COLOURS,GROUPS} from './limb-state.js';
export class LimbViewer extends AtlasViewer{
 constructor(container,options){super(container,options);this.viewState={groups:GROUPS,hidden:[],view:'nerves',selected:null};}
 async loadLimb(state){this.viewState=state;const loaded=await super.load({body:'open3d',layer:'limb',scene:'limb'});if(!loaded)return false;this.controls.minDistance=.006;this.setView(state);this.frameStudy();return true;}
 setView(s){this.viewState=s;this.selected=s.selected;if(!this.selected)this.isolated=false;this.applySelection();}
 applySelection(){const s=this.viewState||{groups:GROUPS,hidden:[]};this.root.traverse(m=>{if(!m.isMesh)return;const chosen=m.userData.atlasId===this.selected;m.visible=s.groups.includes(m.userData.tissue_group)&&!s.hidden.includes(m.userData.atlasId)&&(!this.isolated||chosen);const base=m.userData.anatomy_kind==='artery'?0xb54b43:m.userData.anatomy_kind==='vein'?0x496fa1:COLOURS[m.userData.tissue_group];m.material.color.setHex(chosen?0x70aa92:base);m.material.emissive.setHex(chosen?0x193f32:0);m.material.emissiveIntensity=chosen?.14:0;});this.requestRender();}
 frameStudy(all=false){if(!this.meshes?.length)return;const knee=['knee','ligaments','surfaces'].includes(this.viewState?.view);const box=new THREE.Box3();this.meshes.filter(m=>all||!knee||['ligament','cartilage','meniscus','capsule'].includes(m.userData.tissue_group)).forEach(m=>box.expandByObject(m));this.fitBox(box,new THREE.Vector3(0,0,1),1.3);}
 reset(){this.isolated=false;this.applySelection();this.frameStudy();this.reportOrientation();}
 reportOrientation(){const d=this.camera.position.clone().sub(this.controls.target).normalize();this.callbacks.onOrientation?.(d.z>.92?'SOURCE-FRAME FRONT':d.z<-.92?'SOURCE-FRAME BACK':'SOURCE-FRAME OBLIQUE');}
}

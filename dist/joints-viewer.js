import * as THREE from 'three';
import {AtlasViewer} from './viewer.js';
import {COLOURS,GROUPS} from './joints-state.js';
export class JointsViewer extends AtlasViewer{
 constructor(container,options){super(container,options);this.viewState={groups:GROUPS,hidden:[],region:'gh',view:'overview',selected:null};}
 async loadJoints(state){this.viewState=state;const loaded=await super.load({body:'open3d',layer:'joints',scene:'joints'});if(!loaded)return false;this.controls.minDistance=.004;this.setView(state);this.frameStudy();return true;}
 setView(s){this.viewState=s;this.selected=s.selected;if(!this.selected)this.isolated=false;this.applySelection();}
 applySelection(){const s=this.viewState||{groups:GROUPS,hidden:[],region:'gh'};this.root.traverse(m=>{if(!m.isMesh)return;const chosen=m.userData.atlasId===this.selected,regional=s.region==='girdle'||m.userData.joint_regions.includes(s.region);m.visible=regional&&s.groups.includes(m.userData.tissue_group)&&!s.hidden.includes(m.userData.atlasId)&&(!this.isolated||chosen);m.material.color.setHex(chosen?0x70aa92:COLOURS[m.userData.tissue_group]);m.material.emissive.setHex(chosen?0x193f32:0);m.material.emissiveIntensity=chosen?.14:0;});this.requestRender();}
 frameStudy(all=false){
  if(!this.meshes?.length)return;const s=this.viewState,box=new THREE.Box3();this.meshes.filter(m=>(s.region==='girdle'||m.userData.joint_regions.includes(s.region))&&(all||(s.view==='bones'?m.userData.tissue_group==='bone':m.userData.tissue_group!=='bone'))).forEach(m=>box.expandByObject(m));
  const direction=s.view==='reveal'&&s.region==='gh'?new THREE.Vector3(-1,.12,.65):new THREE.Vector3(0,0,1);this.fitBox(box,direction,1.4);
 }
 reset(){this.isolated=false;this.applySelection();this.frameStudy();this.reportOrientation();}
 reportOrientation(){const d=this.camera.position.clone().sub(this.controls.target).normalize();this.callbacks.onOrientation?.(d.z>.92?'SOURCE-FRAME FRONT':d.z<-.92?'SOURCE-FRAME BACK':'SOURCE-FRAME OBLIQUE');}
}

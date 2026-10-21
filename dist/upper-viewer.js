import * as THREE from 'three';
import {AtlasViewer} from './viewer.js';
import {COLOURS,GROUPS,BRANCH_VIEW_IDS} from './upper-state.js';
export class UpperViewer extends AtlasViewer{
 constructor(container,options){super(container,options);this.viewState={groups:GROUPS,hidden:[],view:'plexus',selected:null};}
 async loadUpper(state){this.viewState=state;const loaded=await super.load({body:'open3d',layer:'upper',scene:'upper'});if(!loaded)return false;this.controls.minDistance=.006;this.setView(state);this.frameStudy();return true;}
 setView(s){this.viewState=s;this.selected=s.selected;if(!this.selected)this.isolated=false;this.applySelection();}
 applySelection(){
  const s=this.viewState||{groups:GROUPS,hidden:[]};this.root.traverse(m=>{if(!m.isMesh)return;const chosen=m.userData.atlasId===this.selected;m.visible=s.groups.includes(m.userData.tissue_group)&&!s.hidden.includes(m.userData.atlasId)&&(!this.isolated||chosen);m.material.color.setHex(chosen?0x70aa92:COLOURS[m.userData.tissue_group]);m.material.emissive.setHex(chosen?0x193f32:0);m.material.emissiveIntensity=chosen?.14:0;});this.requestRender();
 }
 frameStudy(all=false){
  if(!this.meshes?.length)return;const view=this.viewState?.view,box=new THREE.Box3();
  const include=m=>all||view==='all'||(view==='plexus'?m.userData.tissue_group==='plexus':view==='bones'?m.userData.tissue_group==='bone':view==='branches'?BRANCH_VIEW_IDS.includes(m.userData.atlasId):['muscles','deep-arm'].includes(view)?['plexus','muscle'].includes(m.userData.tissue_group):['plexus','nerve'].includes(m.userData.tissue_group));
  this.meshes.filter(include).forEach(m=>box.expandByObject(m));this.fitBox(box,new THREE.Vector3(0,0,1),view==='plexus'?1.45:1.3);
 }
 reset(){this.isolated=false;this.applySelection();this.frameStudy();this.reportOrientation();}
 reportOrientation(){const d=this.camera.position.clone().sub(this.controls.target).normalize();this.callbacks.onOrientation?.(d.z>.92?'SOURCE-FRAME FRONT':d.z<-.92?'SOURCE-FRAME BACK':'SOURCE-FRAME OBLIQUE');}
}

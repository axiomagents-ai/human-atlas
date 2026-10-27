import * as THREE from 'three';
import {AtlasViewer} from './viewer.js';
import {visibleTongue} from './offline-tongue-state.js';
export class OfflineTongueViewer extends AtlasViewer{
 constructor(container,options){super(container,options);this.viewState={selected:null,all:true,view:'front'};}
 async loadTongue(state,records){return this.loadSource(state,records,'tongue-source','offline-tongue');}
 async loadSource(state,records,layer,scene){const loaded=await super.load({body:'offline',layer,scene});if(!loaded)return false;this.root.traverse(m=>{if(!m.isMesh)return;const r=records.find(r=>r.sourceName===m.name);if(!r)throw Error('Unexpected source object');m.userData.atlasId=r.id;m.userData.sourceNode=r.sourceNode;});this.controls.minDistance=.003;this.setView(state);this.frameStudy();return true;}
 setView(s){this.viewState=s;this.selected=s.selected;this.isolated=false;this.applySelection();}
 applySelection(){const s=this.viewState;this.root.traverse(m=>{if(!m.isMesh)return;m.visible=visibleTongue(m.userData.atlasId,s);m.material.color.setHex(m.userData.atlasId===s.selected?0x659981:0xc8a27c);m.material.emissive.setHex(0);});this.requestRender();}
 frameStudy(){const box=new THREE.Box3();this.meshes.filter(m=>m.visible).forEach(m=>box.expandByObject(m));if(!box.isEmpty())this.fitBox(box,new THREE.Vector3(0,0,this.viewState.view==='back'?-1:1),1.3);}
 reset(){this.applySelection();this.frameStudy();}
 dispose(){this.generation++;if(this.frame)cancelAnimationFrame(this.frame);this.resizeObserver.disconnect();this.controls.dispose();this.disposeGroup(this.root);this.landmarkPin.geometry.dispose();this.landmarkPin.material.dispose();this.renderer.dispose();this.renderer.domElement.remove();}
}

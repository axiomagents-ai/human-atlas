import * as THREE from 'three';
import {OfflineTongueViewer} from './offline-tongue-viewer.js';
import {visibleTongue} from './offline-tongue-state.js';
export class OfflineTracheaViewer extends OfflineTongueViewer{
 constructor(container,options){super(container,options);this.preserveSourceColor=true;}
 async loadTrachea(state,records){return this.loadSource(state,records,'trachea-source','offline-trachea');}
 // A source mesh is also the parent of two source meshes. Keep traversal visible;
 // control each rendered surface independently through its material.
 applySelection(){const s=this.viewState;this.root.traverse(m=>{if(!m.isMesh)return;m.visible=true;m.userData.surfaceVisible=visibleTongue(m.userData.atlasId,s);m.material.visible=m.userData.surfaceVisible;m.material.color.setHex(m.userData.atlasId===s.selected?0x659981:0xc8a27c);m.material.emissive.setHex(0);});this.requestRender();}
 frameStudy(){this.root.updateMatrixWorld(true);const box=new THREE.Box3();for(const m of this.meshes){if(!m.userData.surfaceVisible)continue;m.geometry.computeBoundingBox();box.union(m.geometry.boundingBox.clone().applyMatrix4(m.matrixWorld));}if(!box.isEmpty())this.fitBox(box,new THREE.Vector3(0,0,this.viewState.view==='back'?-1:1),1.3);}
 pick(event){const r=this.renderer.domElement.getBoundingClientRect();this.pointer.set((event.clientX-r.left)/r.width*2-1,-(event.clientY-r.top)/r.height*2+1);this.raycaster.setFromCamera(this.pointer,this.camera);const hit=this.raycaster.intersectObjects(this.meshes,false).find(h=>h.object.userData.surfaceVisible);if(hit)this.callbacks.onPick?.(hit.object.userData.atlasId);}
}

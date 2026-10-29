import {OfflineTongueViewer} from './offline-tongue-viewer.js';
export class OfflineLarynxViewer extends OfflineTongueViewer{constructor(container,options){super(container,options);this.preserveSourceColor=true;}async loadLarynx(state,records){return this.loadSource(state,records,'larynx-source','offline-larynx');}}

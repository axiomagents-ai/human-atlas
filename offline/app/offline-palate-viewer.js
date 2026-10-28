import {OfflineTongueViewer} from './offline-tongue-viewer.js';
export class OfflinePalateViewer extends OfflineTongueViewer{async loadPalate(state,records){return this.loadSource(state,records,'palate-source','offline-palate');}}

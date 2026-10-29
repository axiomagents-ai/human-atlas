import {OfflineTracheaViewer} from './offline-trachea-viewer.js';
export class OfflineSegmentalBronchiViewer extends OfflineTracheaViewer{async loadSegmentalBronchi(state,records){return this.loadSource(state,records,'segmental-bronchi-source','offline-segmental-bronchi');}}

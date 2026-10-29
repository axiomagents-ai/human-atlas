import {OfflineTracheaViewer} from './offline-trachea-viewer.js';
export class OfflineMainBronchiViewer extends OfflineTracheaViewer{async loadMainBronchi(state,records){return this.loadSource(state,records,'main-bronchi-source','offline-main-bronchi');}}

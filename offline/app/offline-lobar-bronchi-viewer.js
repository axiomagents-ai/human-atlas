import {OfflineTracheaViewer} from './offline-trachea-viewer.js';
export class OfflineLobarBronchiViewer extends OfflineTracheaViewer{async loadLobarBronchi(state,records){return this.loadSource(state,records,'lobar-bronchi-source','offline-lobar-bronchi');}}

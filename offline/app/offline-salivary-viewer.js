import {OfflineTongueViewer} from './offline-tongue-viewer.js';
export class OfflineSalivaryViewer extends OfflineTongueViewer{async loadSalivary(state,records){return this.loadSource(state,records,'salivary-source','offline-salivary');}}

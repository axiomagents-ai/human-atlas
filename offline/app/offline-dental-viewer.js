import {OfflineTongueViewer} from './offline-tongue-viewer.js';
export class OfflineDentalViewer extends OfflineTongueViewer{async loadDental(state,records){return this.loadSource(state,records,'dental-source','offline-dental');}}

import { Injectable } from '@angular/core';

@Injectable({
  providedIn: 'root'
})
export class DataService {
  sharedDate: string = 'This is a shared data';
  constructor() { }

  updateSharedData(data: string) {
    this.sharedDate = data;
  }
}

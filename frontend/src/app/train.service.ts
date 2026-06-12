import { HttpClient, HttpParams } from '@angular/common/http';
import { Injectable } from '@angular/core';
import { Observable } from 'rxjs';

import { TrainCard, TrainCardPayload } from './train-card';

@Injectable({ providedIn: 'root' })
export class TrainService {
  private readonly apiUrl = 'http://127.0.0.1:8000/api/trains';

  constructor(private readonly http: HttpClient) {}

  getAll(search = '', direction = '', status = ''): Observable<TrainCard[]> {
    let params = new HttpParams();

    if (search.trim()) {
      params = params.set('search', search.trim());
    }

    if (direction) {
      params = params.set('direction', direction);
    }

    if (status) {
      params = params.set('status', status);
    }

    return this.http.get<TrainCard[]>(this.apiUrl, { params });
  }

  create(payload: TrainCardPayload): Observable<TrainCard> {
    return this.http.post<TrainCard>(this.apiUrl, payload);
  }

  update(id: number, payload: Partial<TrainCardPayload>): Observable<TrainCard> {
    return this.http.put<TrainCard>(`${this.apiUrl}/${id}`, payload);
  }

  delete(id: number): Observable<void> {
    return this.http.delete<void>(`${this.apiUrl}/${id}`);
  }
}

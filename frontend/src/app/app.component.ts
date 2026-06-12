import { CommonModule } from '@angular/common';
import { Component, OnInit } from '@angular/core';
import { FormsModule } from '@angular/forms';

import { TrainCard, TrainCardPayload, TrainDirection, TrainStatus } from './train-card';
import { TrainService } from './train.service';

@Component({
  selector: 'app-root',
  standalone: true,
  imports: [CommonModule, FormsModule],
  templateUrl: './app.component.html',
  styleUrl: './app.component.css'
})
export class AppComponent implements OnInit {
  cards: TrainCard[] = [];
  loading = false;
  errorMessage = '';
  successMessage = '';

  search = '';
  directionFilter = '';
  statusFilter = '';

  statuses: TrainStatus[] = ['по расписанию', 'регистрация', 'посадка', 'прибыл', 'отправлен', 'задержан', 'отменен'];
  directions: { value: TrainDirection; label: string }[] = [
    { value: 'departure', label: 'Отправление' },
    { value: 'arrival', label: 'Прибытие' }
  ];

  editingId: number | null = null;

  form: TrainCardPayload = this.getEmptyForm();

  constructor(private readonly trainService: TrainService) {}

  ngOnInit(): void {
    this.loadCards();
  }

  loadCards(): void {
    this.loading = true;
    this.errorMessage = '';

    this.trainService.getAll(this.search, this.directionFilter, this.statusFilter).subscribe({
      next: (cards) => {
        this.cards = cards;
        this.loading = false;
      },
      error: () => {
        this.errorMessage = 'Не удалось загрузить карточки. Проверьте, запущен ли Python API.';
        this.loading = false;
      }
    });
  }

  save(): void {
    this.errorMessage = '';
    this.successMessage = '';

    const payload = this.normalizePayload(this.form);

    if (this.editingId === null) {
      this.trainService.create(payload).subscribe({
        next: () => {
          this.successMessage = 'Карточка добавлена';
          this.resetForm();
          this.loadCards();
        },
        error: () => this.errorMessage = 'Не удалось добавить карточку. Проверьте заполнение полей.'
      });
      return;
    }

    this.trainService.update(this.editingId, payload).subscribe({
      next: () => {
        this.successMessage = 'Карточка изменена';
        this.resetForm();
        this.loadCards();
      },
      error: () => this.errorMessage = 'Не удалось изменить карточку. Проверьте заполнение полей.'
    });
  }

  edit(card: TrainCard): void {
    this.editingId = card.id;
    this.form = {
      train_number: card.train_number,
      train_name: card.train_name ?? '',
      direction: card.direction,
      origin_station: card.origin_station,
      destination_station: card.destination_station,
      intermediate_stations: card.intermediate_stations ?? '',
      scheduled_time: this.toDateTimeLocal(card.scheduled_time),
      actual_time: card.actual_time ? this.toDateTimeLocal(card.actual_time) : null,
      platform: card.platform ?? '',
      track_number: card.track_number ?? '',
      status: card.status,
      train_type: card.train_type ?? '',
      carrier: card.carrier ?? '',
      notes: card.notes ?? ''
    };
    window.scrollTo({ top: 0, behavior: 'smooth' });
  }

  remove(card: TrainCard): void {
    const confirmed = confirm(`Удалить карточку поезда ${card.train_number}?`);
    if (!confirmed) {
      return;
    }

    this.trainService.delete(card.id).subscribe({
      next: () => {
        this.successMessage = 'Карточка удалена';
        this.loadCards();
      },
      error: () => this.errorMessage = 'Не удалось удалить карточку'
    });
  }

  resetForm(): void {
    this.editingId = null;
    this.form = this.getEmptyForm();
  }

  clearFilters(): void {
    this.search = '';
    this.directionFilter = '';
    this.statusFilter = '';
    this.loadCards();
  }

  directionLabel(direction: TrainDirection): string {
    return direction === 'departure' ? 'Отправление' : 'Прибытие';
  }

  private getEmptyForm(): TrainCardPayload {
    const now = new Date();
    now.setMinutes(now.getMinutes() - now.getTimezoneOffset());
    const localDateTime = now.toISOString().slice(0, 16);

    return {
      train_number: '',
      train_name: '',
      direction: 'departure',
      origin_station: 'Москва (Казанский вокзал)',
      destination_station: '',
      intermediate_stations: '',
      scheduled_time: localDateTime,
      actual_time: null,
      platform: '',
      track_number: '',
      status: 'по расписанию',
      train_type: '',
      carrier: 'ФПК',
      notes: ''
    };
  }

  private normalizePayload(payload: TrainCardPayload): TrainCardPayload {
    return {
      ...payload,
      train_name: payload.train_name?.trim() || null,
      intermediate_stations: payload.intermediate_stations?.trim() || null,
      actual_time: payload.actual_time || null,
      platform: payload.platform?.trim() || null,
      track_number: payload.track_number?.trim() || null,
      train_type: payload.train_type?.trim() || null,
      carrier: payload.carrier?.trim() || null,
      notes: payload.notes?.trim() || null,
    };
  }

  private toDateTimeLocal(value: string): string {
    return value.slice(0, 16);
  }
}

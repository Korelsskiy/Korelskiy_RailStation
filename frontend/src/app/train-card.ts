export type TrainDirection = 'arrival' | 'departure';
export type TrainStatus = 'по расписанию' | 'регистрация' | 'посадка' | 'прибыл' | 'отправлен' | 'задержан' | 'отменен';

export interface TrainCard {
  id: number;
  train_number: string;
  train_name?: string | null;
  direction: TrainDirection;
  origin_station: string;
  destination_station: string;
  intermediate_stations?: string | null;
  scheduled_time: string;
  actual_time?: string | null;
  platform?: string | null;
  track_number?: string | null;
  status: TrainStatus;
  train_type?: string | null;
  carrier?: string | null;
  notes?: string | null;
  created_at?: string | null;
  updated_at?: string | null;
}

export type TrainCardPayload = Omit<TrainCard, 'id' | 'created_at' | 'updated_at'>;

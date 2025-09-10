export interface ApiResponse<T> {
  success: boolean;
  message?: string;
  data?: T;
}

export interface ErrorResponse {
  success: false;
  message: string;
}

export interface UserApiResponse {
  id: string;
  name: string;
  email: string;
  createdAt: string;
  updatedAt: string;
}

export interface AttendanceApiResponse {
  id: string;
  userId: string;
  timestamp: string;
  status: 'present' | 'absent' | 'late';
}

export interface LeaveApiResponse {
  id: string;
  userId: string;
  startDate: string;
  endDate: string;
  reason: string;
  status: 'approved' | 'pending' | 'rejected';
}

export interface NotificationApiResponse {
  id: string;
  userId: string;
  message: string;
  timestamp: string;
  read: boolean;
}
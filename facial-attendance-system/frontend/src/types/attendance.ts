export interface Attendance {
    id: string;
    userId: string;
    checkInTime: Date;
    checkOutTime: Date | null;
    date: Date;
    status: 'present' | 'absent' | 'leave';
    geolocation: {
        latitude: number;
        longitude: number;
    };
}
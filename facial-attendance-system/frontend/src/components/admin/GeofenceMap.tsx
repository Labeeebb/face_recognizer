import React, { useEffect, useState } from 'react';
import { MapContainer, TileLayer, Marker, Popup } from 'react-leaflet';
import 'leaflet/dist/leaflet.css';

const GeofenceMap = () => {
    const [geofences, setGeofences] = useState([]);

    useEffect(() => {
        // Fetch geofences from the API
        const fetchGeofences = async () => {
            const response = await fetch('/api/geofence');
            const data = await response.json();
            setGeofences(data);
        };

        fetchGeofences();
    }, []);

    return (
        <MapContainer center={[51.505, -0.09]} zoom={13} style={{ height: '100vh', width: '100%' }}>
            <TileLayer
                url="https://{s}.tile.openstreetmap.org/{z}/{x}/{y}.png"
                attribution='&copy; <a href="https://www.openstreetmap.org/copyright">OpenStreetMap</a> contributors'
            />
            {geofences.map((geofence) => (
                <Marker key={geofence.id} position={[geofence.latitude, geofence.longitude]}>
                    <Popup>
                        <strong>{geofence.name}</strong><br />
                        {geofence.description}
                    </Popup>
                </Marker>
            ))}
        </MapContainer>
    );
};

export default GeofenceMap;
import React from 'react';
import GeofenceMap from '../../../components/admin/GeofenceMap';

const GeofencePage = () => {
    return (
        <div className="p-4">
            <h1 className="text-2xl font-bold mb-4">Geofence Configuration</h1>
            <GeofenceMap />
        </div>
    );
};

export default GeofencePage;
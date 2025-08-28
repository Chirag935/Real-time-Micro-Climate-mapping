import React, { useEffect, useState } from 'react';
import { MapContainer, TileLayer, Marker, Popup } from 'react-leaflet';
import 'leaflet/dist/leaflet.css';
import axios from 'axios';

function App() {
  const [data, setData] = useState([]);

  useEffect(() => {
    // Fetch micro-climate data from backend
    axios.get('http://localhost:8000/api/microclimate/latest')
      .then(res => setData(res.data))
      .catch(() => setData([]));
  }, []);

  return (
    <div style={{ height: '100vh', width: '100vw' }}>
      <h2 style={{ position: 'absolute', zIndex: 1000, background: '#fff9', padding: '10px' }}>Urban Micro-Climate Map</h2>
      <MapContainer center={[28.6139, 77.2090]} zoom={12} style={{ height: '100%', width: '100%' }}>
        <TileLayer url="https://{s}.tile.openstreetmap.org/{z}/{x}/{y}.png" />
        {data.map((point, idx) => (
          <Marker key={idx} position={[point.lat, point.lon]}>
            <Popup>
              <b>Webcam:</b> {point.webcam_url}<br/>
              <b>Sunlight:</b> {point.sunlight ? 'Yes' : 'No'}<br/>
              <b>Rain:</b> {point.rain ? 'Yes' : 'No'}<br/>
              <b>Wind:</b> {point.wind ? 'Yes' : 'No'}
            </Popup>
          </Marker>
        ))}
      </MapContainer>
    </div>
  );
}

export default App;

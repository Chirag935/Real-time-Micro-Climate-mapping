# Real-time Urban Micro-Climate Map using Public Webcams

This project creates a hyper-local "comfort map" of a city by analyzing public webcam feeds in real time, using computer vision to estimate sun, wind, and rain conditions. The results are visualized on an interactive map for planners, delivery services, or the public.

## Features
- Real-time webcam ingestion and micro-climate analysis (sun, wind, rain)
- Computer vision pipeline using OpenCV
- FastAPI backend with WebSocket support
- Redis for real-time cache, PostgreSQL + PostGIS for historical geo-data
- React frontend with Leaflet/Mapbox for visualization

## Getting Started
See the `backend/README.md` and `frontend/README.md` for setup instructions.

---

## Project Structure
- `backend/` — FastAPI, CV pipeline, database
- `frontend/` — React app, map visualization
- `docs/` — Documentation

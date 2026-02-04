# Cryptocurrency Price API - Flask & Kubernetes

REST API for fetching cryptocurrency prices with Redis caching, containerized with Docker and orchestrated with Kubernetes.

---

## Overview

Production-grade Flask API that fetches cryptocurrency prices from CoinGecko API with Redis caching. Deployed on Kubernetes with persistent storage, load balancing, and automatic scaling. Features configurable cache expiration and environment-based configuration.

---

## Architecture

**Backend:** Flask REST API with Redis caching  
**Containerization:** Docker with image registry (aroutttin/flaskserver)  
**Orchestration:** Kubernetes (2 Flask replicas, 1 Redis instance)  
**Storage:** Persistent Volumes for Redis data durability  
**Load Balancing:** Kubernetes Services with LoadBalancer type  

---

## Project Structure

```
├── main.py                 # Flask API application
├── requirements.txt        # Python dependencies
├── Dockerfile             # Docker container image
├── config.yaml            # Kubernetes ConfigMap (environment variables)
├── deploy.yaml            # Flask Deployment (2 replicas)
├── redis-deploy.yaml      # Redis Deployment
├── redis-service.yaml     # Redis Service
├── redis-pv.yaml          # Persistent Volume & PVC
├── redis-pvc.yaml         # Persistent Volume Claim
└── Service.yaml           # Flask LoadBalancer Service
```

---

## API Endpoints

**GET `/`** - Fetch cryptocurrency price
- Returns cached price if available
- Fetches from CoinGecko API if cache miss
- Auto-caches result with configurable TTL

---

## Key Features

✓ **Redis Caching:** Configurable TTL reduces API calls  
✓ **Kubernetes Native:** Deployments, Services, Persistent Volumes  
✓ **High Availability:** 2 Flask replicas with load balancing  
✓ **Data Persistence:** Redis data survives pod restarts  
✓ **Environment Configuration:** ConfigMap-based settings  
✓ **Docker Containerization:** Production-ready images  

---

## Configuration

Environment variables (via ConfigMap):
- `coin_name` - Cryptocurrency to fetch (default: bitcoin)
- `port` - Flask port (default: 8080)
- `expire_time` - Cache TTL in seconds (default: 300)

---

## Technologies

**Backend:** Flask, Redis client  
**External API:** CoinGecko (cryptocurrency data)  
**Containerization:** Docker  
**Orchestration:** Kubernetes (Deployments, Services, PV/PVC)  
**Concepts:** Caching, microservices, cloud-native architecture

---

## Deployment

```bash
# Apply Kubernetes manifests
kubectl apply -f config.yaml
kubectl apply -f redis-pv.yaml
kubectl apply -f redis-deploy.yaml
kubectl apply -f redis-service.yaml
kubectl apply -f deploy.yaml
kubectl apply -f Service.yaml

# Check status
kubectl get pods
kubectl get svc
```

---

## Author

**Aroutin Nazarian**
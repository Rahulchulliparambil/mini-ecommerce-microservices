
Mini E-commerce Microservices Assignment
=======================================

## 🧾 Project Summary

The **Mini E-Commerce Application** demonstrates a scalable microservices architecture developed as part of the *Scalable Services Assignment*.  
It includes independent **Product** and **Order** services built with **FastAPI**, containerized with **Docker**, and orchestrated via **Kubernetes (Minikube)**.  
This setup highlights service scalability, REST-based communication, and local deployment automation using Kubernetes manifests.

This package contains two microservices (Product Service and Order Service) implemented with FastAPI,
Dockerized, and ready to be deployed to Docker Compose or Kubernetes (Minikube).

Structure:
- product-service/  (FastAPI app on port 8001)
- order-service/    (FastAPI app on port 8002)
- docker-compose.yml
- k8s/ (Kubernetes manifests for deployments and services)
- postman_collection.json (sample requests)

Part 1: Design (brief)
----------------------
Application: Mini e-commerce (catalog + ordering)
Business capabilities mapped to services:
- Product Management -> Product Service (catalog, stock)
- Ordering -> Order Service (creates orders, calls Product Service to validate & decrement stock)
System operations (high level):
- Queries: List products, Get product, List orders
- Commands: Create product, Decrement stock, Create order
Service collaboration:
- Order Service calls Product Service over HTTP to validate product and decrement stock (synchronous REST).

Part 2: Implementation
----------------------
Technologies used:
- FastAPI (Python) for services
- SQLite for lightweight local persistence (each service stores data under /data inside container)
- REST (HTTP) for inter-service communication (Order -> Product)
- Docker for containerization

Two services implemented:
1) Product Service: GET /products, GET /products/{id}, POST /products, POST /products/{id}/decrement
2) Order Service: POST /orders, GET /orders (calls Product Service)

Part 3: Deployment (summary)
----------------------------
- Docker Compose: Build and run both services locally.
- Kubernetes (Minikube): Build docker images, tag as product-service:latest and order-service:latest, load into Minikube, apply manifests in /k8s.

Step-by-step - Docker Compose (local)
------------------------------------
1. From repository root, build and run:
   docker compose build
   docker compose up -d
2. Product API: http://localhost:8001/products
   Order API: http://localhost:8002/orders

Step-by-step - Minikube (local)
-------------------------------
1. Start minikube: minikube start
2. Build images and load into minikube (example commands):
   # from repository root
   docker build -t product-service:latest ./product-service
   docker build -t order-service:latest ./order-service
   # if using minikube docker env, or use 'minikube image load' to load images:
   minikube image load product-service:latest
   minikube image load order-service:latest
3. Apply k8s manifests:
   kubectl apply -f k8s/product-deployment.yaml
   kubectl apply -f k8s/order-deployment.yaml
4. To access services from host for testing:
   kubectl port-forward svc/product-service 8001:8001 &
   kubectl port-forward svc/order-service 8002:8002 &
   Then hit http://localhost:8001/products and http://localhost:8002/orders

Files included below. See each service README for specifics.
=======
# mini-ecommerce-microservices
Scalable Services Assignment - Mini E-Commerce Application using FastAPI, Docker, and Kubernetes


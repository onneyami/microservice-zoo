# DevOps Project: Microservices on Kubernetes

Этот проект демонстрирует развёртывание двух микросервисов (users и orders) в Kubernetes с использованием PostgreSQL, ConfigMaps, Secrets, Ingress и проверок готовности.

## Архитектура

- **users** — сервис для управления пользователями, хранит данные в PostgreSQL (база usersdb).
- **orders** — сервис для создания заказов, проверяет существование пользователя через вызов к users, хранит заказы в памяти (для простоты).
- **PostgreSQL** — общая база данных для users (и orders, если нужно).
- **Ingress** — обеспечивает доступ к сервисам извне по домену `microservices.local`.

## Технологии

- Python/Flask
- Docker
- Kubernetes (minikube)
- PostgreSQL
- Git

## Предварительные требования

- Установленный Docker
- Установленный minikube
- Установленный kubectl
- Аккаунт на Docker Hub (для публикации образов)

## Запуск проекта

### 1. Клонирование репозитория

```bash
git clone <url-репозитория>
cd devops-project-4
```

### 2. Запуск minikube и развёртывание

```bash
minikube start
minikube addons enable ingress

kubectl apply -f k8s/namespace.yaml
kubectl create secret generic postgres-secret \
  --namespace=microservices-demo \
  --from-literal=POSTGRES_USER=postgres \
  --from-literal=POSTGRES_PASSWORD=mysecretpassword

kubectl apply -f k8s/postgres/
kubectl apply -f k8s/users/
kubectl apply -f k8s/orders/
kubectl apply -f k8s/ingress.yaml
```

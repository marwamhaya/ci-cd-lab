# Spring Boot container and microservices exercises

The user service exposes `/hello` and `/greet` for the Spring Boot
container exercise. Set `GREETING` to change the greeting. The user,
product and order services are separate Maven modules. The order service
checks the user and product APIs before creating an order. Data is held
in memory for this exercise.

## Local build and verification

With Java 17 or later and Maven installed, run from this directory.

```sh
mvn package
python3 smoke-test.py
```

## Docker Compose

```sh
docker compose up --build -d
curl -X POST http://localhost:8081/api/users -H 'Content-Type: application/json' -d '{"name":"Jean","email":"jean@example.com"}'
curl -X POST http://localhost:8082/api/products -H 'Content-Type: application/json' -d '{"name":"Notebook","price":12.5}'
curl -X POST http://localhost:8083/api/orders -H 'Content-Type: application/json' -d '{"userId":1,"productId":1}'
docker compose logs
docker compose down
```

The Dockerfile builds each module in a Maven stage and copies its JAR into
the Java runtime image. Compose supplies the service URLs for the order API.

## Local Kubernetes

With the `ci-cd-lab` Minikube profile running and the Compose images built,
load the images and deploy the services.

```sh
minikube -p ci-cd-lab image load spring-labs-user-service:latest
minikube -p ci-cd-lab image load spring-labs-product-service:latest
minikube -p ci-cd-lab image load spring-labs-order-service:latest
kubectl --context ci-cd-lab apply -f k8s/namespace.yaml
kubectl --context ci-cd-lab apply -f k8s/user.yaml -f k8s/product.yaml -f k8s/order.yaml
kubectl --context ci-cd-lab -n spring-labs rollout status deployment/user-service
kubectl --context ci-cd-lab -n spring-labs rollout status deployment/product-service
kubectl --context ci-cd-lab -n spring-labs rollout status deployment/order-service
python3 k8s-smoke-test.py
```

The local Maven build, HTTP smoke test, all three Docker image builds,
Compose communication and Kubernetes rollouts passed. The Kubernetes
smoke test creates sample in-memory records. Remove the lab namespace with
`kubectl --context ci-cd-lab delete namespace spring-labs`.

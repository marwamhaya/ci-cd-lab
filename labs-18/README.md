# Lab 18 — ConfigMap

This exercise supplies a non-sensitive greeting to the Spring Boot app
through a ConfigMap environment variable.

```sh
kubectl --context ci-cd-lab apply -f labs-18/namespace.yaml
kubectl --context ci-cd-lab apply -f labs-18/config.yaml
kubectl --context ci-cd-lab -n lab-config rollout status deployment/greeting
python3 labs-18/check.py
```

The check returned `Bonjour depuis Spring Boot!` on the local cluster.
Environment variables are read when the container starts. Restart the
deployment after changing the ConfigMap to pick up the new value.
The Secret portion of the lab is not implemented.

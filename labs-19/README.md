# Lab 19 — Persistent storage

This local Minikube exercise uses a static 3 GiB hostPath volume and a
claim. A writer stores two sample products in a JSON file. A separate
reader confirms the file remains after the writer pod is deleted.

```sh
kubectl --context ci-cd-lab apply -f labs-19/namespace.yaml
kubectl --context ci-cd-lab apply -f labs-19/storage.yaml
kubectl --context ci-cd-lab -n lab-storage apply -f labs-19/writer.yaml
kubectl --context ci-cd-lab -n lab-storage wait --for=jsonpath='{.status.phase}'=Succeeded pod/products-writer --timeout=120s
kubectl --context ci-cd-lab -n lab-storage delete pod products-writer
kubectl --context ci-cd-lab -n lab-storage apply -f labs-19/reader.yaml
kubectl --context ci-cd-lab -n lab-storage wait --for=jsonpath='{.status.phase}'=Succeeded pod/products-reader --timeout=120s
kubectl --context ci-cd-lab -n lab-storage logs products-reader
kubectl --context ci-cd-lab -n lab-storage get pvc
```

The claim reached Bound and the reader returned both products after
the writer was deleted. This verifies file persistence on the local
node. The MySQL and Secret portions of the lab remain unimplemented.

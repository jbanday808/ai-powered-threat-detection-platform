#!/usr/bin/env bash
# Step 1: Stop on errors rather than continue with a partially completed setup.
set -euo pipefail

# Step 2: Select the target lab settings. Installation requires separate approval for cloud changes.
NAMESPACE="${NAMESPACE:-falco}"
RELEASE_NAME="${RELEASE_NAME:-falco}"
CHART_NAME="${CHART_NAME:-falcosecurity/falco}"

# Step 3: Locate the repository's monitoring configuration and detection rules.
SCRIPT_DIR="$(cd "$(dirname "${BASH_SOURCE[0]}")" && pwd)"
REPO_ROOT="$(cd "${SCRIPT_DIR}/.." && pwd)"
VALUES_FILE="${REPO_ROOT}/falco/helm/values.yaml"
RULES_FILE="${REPO_ROOT}/falco/rules/custom-rules.yaml"

# Step 4: Confirm the required Kubernetes management tools are available.
command -v helm >/dev/null 2>&1 || {
  echo "helm is required but was not found in PATH" >&2
  exit 1
}

command -v kubectl >/dev/null 2>&1 || {
  echo "kubectl is required but was not found in PATH" >&2
  exit 1
}

# Step 5: Prepare the chart source for the approved monitoring installation.
helm repo add falcosecurity https://falcosecurity.github.io/charts
helm repo update

# Step 6: Prepare the approved lab namespace.
kubectl create namespace "${NAMESPACE}" --dry-run=client -o yaml | kubectl apply -f -

# Step 7: Install or update the monitoring configuration only in the authorized lab.
helm upgrade --install "${RELEASE_NAME}" "${CHART_NAME}" \
  --namespace "${NAMESPACE}" \
  --values "${VALUES_FILE}" \
  --set "falcosidekick.webui.redis.storageEnabled=false" \
  --set-file "customRules.custom-rules\\.yaml=${RULES_FILE}" \
  --wait

echo
# Step 8: Display the installation status and references for reviewing monitoring results.
echo "Falco installed in namespace: ${NAMESPACE}"
echo "View Falco logs:"
echo "  kubectl logs -n ${NAMESPACE} -l app.kubernetes.io/name=falco -c falco --tail=100 -f"
echo
echo "Open Falcosidekick UI locally:"
echo "  kubectl port-forward -n ${NAMESPACE} svc/${RELEASE_NAME}-falcosidekick-ui 2802:2802"
echo "  http://localhost:2802"

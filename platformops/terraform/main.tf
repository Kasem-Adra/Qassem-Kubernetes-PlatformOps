terraform {
  required_version = ">= 1.5.0"
}

provider "kubernetes" {}

resource "kubernetes_namespace" "platform" {
  metadata {
    name = "qassem-platform"
  }
}

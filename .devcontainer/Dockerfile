FROM python:3.12-slim

# Install system dependencies
RUN apt-get update && apt-get install -y \
    curl \
    unzip \
    wget \
    default-jre \
    && rm -rf /var/lib/apt/lists/*

# Install Terraform for aarch64 from Yandex Cloud mirror
RUN wget -q https://hashicorp-releases.yandexcloud.net/terraform/1.14.3/terraform_1.14.3_linux_arm64.zip -O terraform.zip && \
    unzip -q terraform.zip -d /tmp && \
    mv /tmp/terraform /usr/local/bin/terraform && \
    rm terraform.zip && \
    chmod +x /usr/local/bin/terraform && \
    terraform version

RUN curl -sSL https://storage.yandexcloud.net/yandexcloud-yc/install.sh | bash

RUN echo 'provider_installation { \
  network_mirror { \
    url = "https://terraform-mirror.yandexcloud.net/" \
    include = ["registry.terraform.io/*/*"] \
  } \
  direct { \
    exclude = ["registry.terraform.io/*/*"] \
  } \
}' > ~/.terraformrc

RUN chmod 600 ~/.terraformrc

# Set working directory
WORKDIR /workspaces

# Copy requirements file
COPY requirements.txt /tmp/requirements.txt

# Install Python dependencies
RUN pip install --no-cache-dir -r /tmp/requirements.txt

# Keep container running
CMD ["sleep", "infinity"]


FROM public.ecr.aws/careers360/cnext-backend-base:arm64 AS base

FROM base AS backend

# Configure project
WORKDIR /home/ubuntu/main/CORE-360-backend
COPY requirements.txt /home/ubuntu/main/CORE-360-backend/requirements.txt
RUN pip3 install -r requirements.txt

COPY . /home/ubuntu/main/CORE-360-backend
EXPOSE 8081
ENTRYPOINT bash ./run.bash

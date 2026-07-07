IMAGE_NAME = sentiment-app
CONTAINER_NAME = sentiment-app-container
PORT = 8501

build:
	docker build -t $(IMAGE_NAME) .

run:
	docker run --rm --name $(CONTAINER_NAME) -p $(PORT):8501 $(IMAGE_NAME)

stop:
	docker stop $(CONTAINER_NAME)

clean:
	-docker rm -f $(CONTAINER_NAME)
	-docker rmi $(IMAGE_NAME)

.PHONY: build run stop clean

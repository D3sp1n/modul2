FROM python:3.12-slim

WORKDIR /Diachenko

COPY . .

ENV STUDENT_SURNAME=Diachenko

CMD ["bash"]
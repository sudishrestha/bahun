# Placeholder image: serves a branded "coming soon" page until the real
# React app lands. Replace with a multi-stage build (node -> nginx) when
# the frontend code exists.
FROM nginx:1.27-alpine

COPY public/ /usr/share/nginx/html/
COPY nginx.conf /etc/nginx/conf.d/default.conf

EXPOSE 80

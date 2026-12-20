FROM composer:2 AS build
RUN composer create-project laravel/laravel:^12.0 /app --no-interaction
WORKDIR /app
COPY overlay/ .
RUN composer install --no-dev --optimize-autoloader --ignore-platform-reqs

FROM php:8.2-fpm-alpine
RUN apk add --no-cache nginx && docker-php-ext-install pdo_mysql opcache \
 && sed -i 's/^pm = .*/pm = static/; s/^pm.max_children = .*/pm.max_children = 20/' /usr/local/etc/php-fpm.d/www.conf
WORKDIR /var/www
COPY --from=build /app .
COPY docker/nginx.conf /etc/nginx/http.d/default.conf
RUN chown -R www-data:www-data storage bootstrap/cache
EXPOSE 8000
CMD ["sh","-c","php-fpm -D && nginx -g 'daemon off;'"]

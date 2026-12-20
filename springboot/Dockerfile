# Build
FROM maven:3.9-eclipse-temurin-21-alpine AS build
WORKDIR /app
COPY pom.xml .
RUN mvn -B dependency:go-offline
COPY src src
RUN mvn -B package -DskipTests
# Runtime : JRE seulement
FROM eclipse-temurin:21-jre-alpine
COPY --from=build /app/target/product-api-spring-1.0.jar /app.jar
USER nobody
EXPOSE 8080
ENTRYPOINT ["java","-jar","/app.jar"]

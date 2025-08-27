# Use the official Alpine-based OpenJDK image as the base image
FROM adoptopenjdk/openjdk11:x86_64-alpine-jdk-11.0.20_8
# Set the Gradle version
ARG GRADLE_VERSION=7.0

# Install dependencies
RUN apk add --no-cache curl unzip

# Download and install Gradle
RUN curl -L -o gradle.zip "https://services.gradle.org/distributions/gradle-${GRADLE_VERSION}-bin.zip" && \
    unzip gradle.zip && \
    mv gradle-${GRADLE_VERSION} /opt/gradle && \
    ln -s /opt/gradle/bin/gradle /usr/bin/gradle && \
    rm gradle.zip

# Set the entrypoint to the Gradle executable
ENTRYPOINT ["gradle"]

# By default, run `gradle help` when the container starts (this can be overridden by the user)
CMD ["help"]

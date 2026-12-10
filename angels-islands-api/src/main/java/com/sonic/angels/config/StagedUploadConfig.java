package com.sonic.angels.config;

import com.sonic.angels.service.StorageService;
import com.sonic.angels.upload.StagedMultipartResolver;
import org.springframework.boot.autoconfigure.web.servlet.MultipartProperties;
import org.springframework.context.annotation.Bean;
import org.springframework.context.annotation.Configuration;
import org.springframework.util.StringUtils;
import org.springframework.web.servlet.DispatcherServlet;

import java.nio.file.Path;

/** Takes the place of Spring Boot's multipart resolver: the same one, which also accepts files staged in the bucket (upload/). */
@Configuration
public class StagedUploadConfig {

    @Bean(name = DispatcherServlet.MULTIPART_RESOLVER_BEAN_NAME)
    public StagedMultipartResolver multipartResolver(StorageService storage, MultipartProperties props) {
        StagedMultipartResolver r = new StagedMultipartResolver(storage::downloadTo,
                props.getMaxFileSize().toBytes(), props.getMaxRequestSize().toBytes(),
                StringUtils.hasText(props.getLocation()) ? Path.of(props.getLocation()) : null);
        r.setResolveLazily(props.isResolveLazily());
        r.setStrictServletCompliance(props.isStrictServletCompliance());
        return r;
    }
}

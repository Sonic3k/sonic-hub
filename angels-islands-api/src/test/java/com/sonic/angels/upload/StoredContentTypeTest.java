package com.sonic.angels.upload;

import com.sonic.angels.service.StorageService;
import org.junit.jupiter.api.Test;

import static org.assertj.core.api.Assertions.assertThat;

/**
 * A staged file is copied inside B2 and must end with the Content-Type the streamed upload it replaces stores. With no
 * type given, the SDK's PutObject of a streamed body stores application/octet-stream; B2's own default, which the
 * staging PUT leaves, is binary/octet-stream (found by comparing both paths in production on Mushroom Hills).
 */
class StoredContentTypeTest {

    @Test
    void noTypeIsStoredAsTheSdkStoresIt() {
        assertThat(StorageService.storedContentType(null)).isEqualTo("application/octet-stream");
    }

    @Test
    void aGivenTypeIsKeptAsItIs() {
        for (String t : new String[] {"image/jpeg", "application/octet-stream", "", "image/heic", "video/quicktime", "audio/mpeg"})
            assertThat(StorageService.storedContentType(t)).isEqualTo(t);
    }
}

package com.sonic.angels.media;

import com.sonic.angels.model.entity.MediaFile;
import org.junit.jupiter.api.Test;

import static org.junit.jupiter.api.Assertions.*;

/** A position read from the file replaces an estimate, with what came with it; a plain one changes nothing else. */
class CameraPositionTest {

    @Test
    void replacesAnEstimate() {
        MediaFile m = new MediaFile();
        m.setLatitude(21.03); m.setLongitude(105.81); m.setLocationSource(MediaFile.ESTIMATE); m.setDisplayedAddress("Hồ Gươm");
        m.getOrCreateLocationDetail().setNote("thấy Tháp Rùa");
        assertTrue(m.lacksCameraPosition());
        m.setCameraPosition(21.0286, 105.8522);
        assertFalse(m.lacksCameraPosition());
        assertNull(m.getLocationSource());
        assertNull(m.getDisplayedAddress());
        assertNull(m.getLocationDetail());
        assertEquals(21.0286, m.getLatitude());
    }

    @Test
    void keepsTheAddressOfACameraPosition() {
        MediaFile m = new MediaFile();
        assertTrue(m.lacksCameraPosition());
        m.setCameraPosition(33.8, -118.3); m.setDisplayedAddress("Torrance");
        m.setCameraPosition(33.8001, -118.3001);
        assertEquals("Torrance", m.getDisplayedAddress());
    }
}

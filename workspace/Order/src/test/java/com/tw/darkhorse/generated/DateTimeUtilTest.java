package com.tw.darkhorse.common.util;

import org.junit.jupiter.api.Disabled;
import org.junit.jupiter.api.Test;
import java.time.LocalDateTime;
import java.util.Date;
import java.text.ParseException;
import java.sql.Timestamp;
import static org.junit.jupiter.api.Assertions.*;

public class DateTimeUtilTest {

    @Test
    public void convertToMilliSec() {
        LocalDateTime dateTime = LocalDateTime.now();
        Long result = DateTimeUtil.convertToMilliSec(dateTime);
        assertNotNull(result);
    }

    @Disabled
    @Test
    public void convertToMilliSec_nullDateTime() {
        assertThrows(NullPointerException.class, () -> DateTimeUtil.convertToMilliSec(null));
    }

    @Test
    public void transferTimeStampToLocalDateTime() {
        Long timeStamp = System.currentTimeMillis();
        LocalDateTime result = DateTimeUtil.transferTimeStampToLocalDateTime(timeStamp);
        assertNotNull(result);
    }

    @Disabled
    @Test
    public void transferTimeStampToLocalDateTime_nullTimeStamp() {
        assertThrows(NullPointerException.class, () -> DateTimeUtil.transferTimeStampToLocalDateTime(null));
    }

    @Test
    public void format() {
        LocalDateTime entryDateTime = LocalDateTime.now();
        String result = DateTimeUtil.format(entryDateTime);
        assertNotNull(result);
    }

    @Test
    public void format_nullEntryDateTime() {
        assertThrows(NullPointerException.class, () -> DateTimeUtil.format(null));
    }

    @Test
    public void formatToDate() throws ParseException {
        String dateStr = "2022-01-01 00:00:00";
        Date result = DateTimeUtil.formatToDate(dateStr);
        assertNotNull(result);
    }

    @Disabled
    @Test
    public void formatToDate_nullDateStr() {
        assertThrows(NullPointerException.class, () -> DateTimeUtil.formatToDate(null));
    }

    @Test
    public void formatToDate_invalidDateStr() {
        String invalidDateStr = "invalid date string";
        assertThrows(ParseException.class, () -> DateTimeUtil.formatToDate(invalidDateStr));
    }

    @Test
    public void now() {
        Timestamp result = DateTimeUtil.now();
        assertNotNull(result);
    }
}

package com.tw.darkhorse.common.util;

import org.junit.jupiter.api.Test;
import java.time.LocalDateTime;
import static org.junit.jupiter.api.Assertions.*;

public class DateTimeUtilTest {

    @Test
    public void testConvertToMilliSec_NullInput() {
        assertNull(DateTimeUtil.convertToMilliSec(null));
    }

    @Test
    public void testConvertToMilliSec_EpochTime() {
        LocalDateTime epochTime = LocalDateTime.of(1970, 1, 1, 0, 0, 0);
        assertEquals(0, DateTimeUtil.convertToMilliSec(epochTime));
    }

    @Test
    public void testConvertToMilliSec_PositiveCase() {
        LocalDateTime dateTime = LocalDateTime.of(2022, 1, 1, 0, 0, 0);
        assertTrue(DateTimeUtil.convertToMilliSec(dateTime) > 0);
    }

    @Test
    public void testConvertToMilliSec_NegativeCase() {
        LocalDateTime dateTime = LocalDateTime.of(1969, 12, 31, 23, 59, 59);
        assertTrue(DateTimeUtil.convertToMilliSec(dateTime) < 0);
    }

    @Test
    public void testConvertToMilliSec_BoundaryCase() {
        LocalDateTime dateTime = LocalDateTime.of(999999999, 12, 31, 23, 59, 59);
        assertTrue(DateTimeUtil.convertToMilliSec(dateTime) > 0);
    }


    @Test
    public void testTransferTimeStampToLocalDateTimeWithNullInput() {
        assertNull(transferTimeStampToLocalDateTime(null));
    }

    @Test
    public void testTransferTimeStampToLocalDateTimeWithZeroInput() {
        assertEquals(LocalDateTime.ofEpochSecond(0, 0, ZoneOffset.UTC), transferTimeStampToLocalDateTime(0L));
    }

    @Test
    public void testTransferTimeStampToLocalDateTimeWithPositiveInput() {
        LocalDateTime expected = LocalDateTime.now();
        long input = expected.toEpochSecond(ZoneOffset.UTC);
        assertEquals(expected, transferTimeStampToLocalDateTime(input));
    }

    @Test
    public void testTransferTimeStampToLocalDateTimeWithNegativeInput() {
        LocalDateTime expected = LocalDateTime.ofEpochSecond(-1, 0, ZoneOffset.UTC);
        assertEquals(expected, transferTimeStampToLocalDateTime(-1L));
    }

    @Test
    public void testTransferTimeStampToLocalDateTimeWithMaxValue() {
        LocalDateTime expected = LocalDateTime.ofEpochSecond(Long.MAX_VALUE, 0, ZoneOffset.UTC);
        assertEquals(expected, transferTimeStampToLocalDateTime(Long.MAX_VALUE));
    }

    @Test
    public void testTransferTimeStampToLocalDateTimeWithMinValue() {
        LocalDateTime expected = LocalDateTime.ofEpochSecond(Long.MIN_VALUE, 0, ZoneOffset.UTC);
        assertEquals(expected, transferTimeStampToLocalDateTime(Long.MIN_VALUE));
    }


    @Test
    public void testFormatWithValidDateTime() {
        LocalDateTime dateTime = LocalDateTime.now();
        String expected = dateTime.format(DateTimeFormatter.ofPattern("yyyy-MM-dd HH:mm:ss"));
        assertEquals(expected, format(dateTime));
    }

    @Test
    public void testFormatWithNullDateTime() {
        assertThrows(NullPointerException.class, () -> format(null));
    }

    @Test
    public void testFormatWithDateTimeAtStartOfYear() {
        LocalDateTime dateTime = LocalDateTime.of(2022, 1, 1, 0, 0, 0);
        String expected = "2022-01-01 00:00:00";
        assertEquals(expected, format(dateTime));
    }

    @Test
    public void testFormatWithDateTimeAtEndOfYear() {
        LocalDateTime dateTime = LocalDateTime.of(2022, 12, 31, 23, 59, 59);
        String expected = "2022-12-31 23:59:59";
        assertEquals(expected, format(dateTime));
    }

    @Test
    public void testFormatWithDateTimeAtStartOfDay() {
        LocalDateTime dateTime = LocalDateTime.of(2022, 1, 1, 0, 0, 0);
        String expected = "2022-01-01 00:00:00";
        assertEquals(expected, format(dateTime));
    }

    @Test
    public void testFormatWithDateTimeAtEndOfDay() {
        LocalDateTime dateTime = LocalDateTime.of(2022, 1, 1, 23, 59, 59);
        String expected = "2022-01-01 23:59:59";
        assertEquals(expected, format(dateTime));
    }


    @Test
    public void testFormatToDate_ValidFormat1() {
        //step1: init data
        String dateStr = "2022-01-01 12:00:00";
        //step2: call service
        Date result = formatToDate(dateStr);
        //step3: assert the result
        assertNotNull(result);
    }

    @Test
    public void testFormatToDate_ValidFormat2() {
        //step1: init data
        String dateStr = "20220101120000";
        //step2: call service
        Date result = formatToDate(dateStr);
        //step3: assert the result
        assertNotNull(result);
    }

    @Test(expected = ParseException.class)
    public void testFormatToDate_InvalidFormat() {
        //step1: init data
        String dateStr = "invalid format";
        //step2: call service
        formatToDate(dateStr);
    }

    @Test(expected = ParseException.class)
    public void testFormatToDate_EmptyString() {
        //step1: init data
        String dateStr = "";
        //step2: call service
        formatToDate(dateStr);
    }

    @Test(expected = NullPointerException.class)
    public void testFormatToDate_NullInput() {
        //step1: init data
        String dateStr = null;
        //step2: call service
        formatToDate(dateStr);
    }


    @Test
    public void testNowFunction() {
        // This test case is designed to check if the 'now' function is returning the current timestamp.
        // The test will call the 'now' function and then immediately call System.currentTimeMillis().
        // The returned timestamp from the 'now' function should be approximately equal to the current time in milliseconds.
        // Due to the time taken to execute the commands, a small difference between the two times is acceptable.

        Timestamp result = now();
        long currentTime = System.currentTimeMillis();

        assertTrue(Math.abs(result.getTime() - currentTime) < 1000);
    }
}
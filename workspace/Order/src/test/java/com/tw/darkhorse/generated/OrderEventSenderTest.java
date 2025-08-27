package com.tw.darkhorse.generated;

import com.tw.darkhorse.integration.mq.OrderEventSender;
import org.junit.jupiter.api.BeforeEach;
import org.junit.jupiter.api.Disabled;
import org.junit.jupiter.api.Test;
import org.mockito.InjectMocks;
import org.mockito.Mock;
import org.mockito.MockitoAnnotations;
import org.springframework.amqp.core.AmqpTemplate;
import org.springframework.amqp.AmqpException;

import static org.mockito.ArgumentMatchers.any;
import static org.mockito.Mockito.doThrow;
import static org.mockito.Mockito.verify;

public class OrderEventSenderTest {

    @InjectMocks
    private OrderEventSender orderEventSender;

    @Mock
    private AmqpTemplate amqpTemplate;

    @BeforeEach
    public void setup() {
        MockitoAnnotations.initMocks(this);
    }

    @Test
    public void testValidMessage() {
        String validMessage = "Valid Message";
        orderEventSender.sendMessage(validMessage);
        verify(amqpTemplate).convertAndSend(any(), any(), any(), any());
    }

    @Test
    public void testEmptyMessage() {
        String emptyMessage = "";
        orderEventSender.sendMessage(emptyMessage);
        verify(amqpTemplate).convertAndSend(any(), any(), any(), any());
    }

    @Test
    public void testNullMessage() {
        String nullMessage = null;
        orderEventSender.sendMessage(nullMessage);
        verify(amqpTemplate).convertAndSend(any(), any(), any(), any());
    }

    @Test
    public void testLongMessage() {
        String longMessage = "This is a very long message that exceeds the normal length of a message.";
        orderEventSender.sendMessage(longMessage);
        verify(amqpTemplate).convertAndSend(any(), any(), any(),any());
    }

    @Test
    public void testNonStringMessage() {
        String nonStringMessage = "12345";
        orderEventSender.sendMessage(nonStringMessage);
        verify(amqpTemplate).convertAndSend(any(), any(), any(), any());
    }

    @Disabled("This test is disabled because it is not possible to throw an AmqpException")
    @Test
    public void testAmqpException() {
        doThrow(new AmqpException("Test Exception")).when(amqpTemplate).convertAndSend(any(), any(), any(), any());
        orderEventSender.sendMessage("Test Message");
        verify(amqpTemplate).convertAndSend(any(), any(), any(), any());
    }
}
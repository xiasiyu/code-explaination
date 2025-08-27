package com.tw.darkhorse.controller;

import com.tw.darkhorse.dto.CreateOrderDto;
import com.tw.darkhorse.dto.Order;
import com.tw.darkhorse.service.impl.OrderServiceImpl;
import org.junit.jupiter.api.Test;
import org.mockito.Mockito;
import org.springframework.http.HttpStatus;
import org.springframework.http.ResponseEntity;

import static org.junit.jupiter.api.Assertions.assertEquals;
import static org.mockito.Mockito.when;

public class OrderControllerTest {

    private final OrderServiceImpl orderService = Mockito.mock(OrderServiceImpl.class);
    private final OrderController orderController = new OrderController(orderService);

    @Test
    public void testCreateOrderWithValidInput() {
        CreateOrderDto createOrderDto = new CreateOrderDto();
        Order order = new Order();
        when(orderService.createOrder(createOrderDto)).thenReturn(order);
        ResponseEntity<Order> response = orderController.createOrder(createOrderDto);
        assertEquals(HttpStatus.CREATED, response.getStatusCode());
        assertEquals(order, response.getBody());
    }

    @Test
    public void testCreateOrderWithInvalidInput() {
        // This test case needs to be implemented based on the validation logic
    }

    @Test
    public void testCreateOrderWithNullInput() {
        ResponseEntity<Order> response = orderController.createOrder(null);
        assertEquals(HttpStatus.BAD_REQUEST, response.getStatusCode());
    }

    @Test
    public void testCreateOrderWithEmptyInput() {
        // This test case needs to be implemented based on the validation logic
    }

    @Test
    public void testCreateOrderWithServiceException() {
        CreateOrderDto createOrderDto = new CreateOrderDto();
        when(orderService.createOrder(createOrderDto)).thenThrow(RuntimeException.class);
        ResponseEntity<Order> response = orderController.createOrder(createOrderDto);
        assertEquals(HttpStatus.INTERNAL_SERVER_ERROR, response.getStatusCode());
    }


    @Test
    public void testCancelOrderWithValidOrderId() {
        // Given a valid orderId
        Long orderId = 1L;

        // When the cancelOrder function is called
        orderServiceImpl.cancelOrder(orderId);

        // Then the order with the given orderId is cancelled successfully
        // This can be verified by checking the status of the order in the database
    }

    @Test
    public void testCancelOrderWithInvalidOrderId() {
        // Given an invalid orderId
        Long orderId = -1L;

        // When the cancelOrder function is called
        // Then an exception is thrown or an error message is returned
        assertThrows(Exception.class, () -> orderServiceImpl.cancelOrder(orderId));
    }

    @Test
    public void testCancelOrderWithNullOrderId() {
        // Given a null orderId
        Long orderId = null;

        // When the cancelOrder function is called
        // Then a NullPointerException is thrown
        assertThrows(NullPointerException.class, () -> orderServiceImpl.cancelOrder(orderId));
    }

    @Test
    public void testCancelOrderWithNonExistingOrderId() {
        // Given an orderId that does not exist in the database
        Long orderId = 9999L;

        // When the cancelOrder function is called
        // Then an exception is thrown or an error message is returned
        assertThrows(Exception.class, () -> orderServiceImpl.cancelOrder(orderId));
    }

    @Test
    public void testCancelOrderWithAlreadyCancelledOrderId() {
        // Given an orderId that has already been cancelled
        Long orderId = 2L; // Assume this order has already been cancelled

        // When the cancelOrder function is called
        // Then an exception is thrown or an error message is returned
        assertThrows(Exception.class, () -> orderServiceImpl.cancelOrder(orderId));
    }


    @Test
    public void testGetOrdersWithValidUserId() {
        //step1: init data
        Long userId = 1L;
        //step2: call service
        List<Order> orders = orderService.getOrders(userId);
        //step3: verify the result
        assertNotNull(orders);
        assertFalse(orders.isEmpty());
    }

    @Test
    public void testGetOrdersWithInvalidUserId() {
        //step1: init data
        Long userId = -1L;
        //step2: call service
        List<Order> orders = orderService.getOrders(userId);
        //step3: verify the result
        assertNotNull(orders);
        assertTrue(orders.isEmpty());
    }

    @Test
    public void testGetOrdersWithNullUserId() {
        //step1: init data
        Long userId = null;
        //step2: call service
        try {
            orderService.getOrders(userId);
            fail("Should have thrown an exception as userId is null");
        }

    @Test
    public void testGetOrdersWithNonExistingUserId() {
        //step1: init data
        Long userId = 9999L;
        //step2: call service
        List<Order> orders = orderService.getOrders(userId);
        //step3: verify the result
        assertNotNull(orders);
        assertTrue(orders.isEmpty());
    }

    @Test
    public void testGetOrdersWithUserIdHavingMultipleOrders() {
        //step1: init data
        Long userId = 2L;
        //step2: call service
        List<Order> orders = orderService.getOrders(userId);
        //step3: verify the result
        assertNotNull(orders);
        assertFalse(orders.isEmpty());
    }
}
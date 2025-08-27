package com.tw.darkhorse.service.impl;

import com.tw.darkhorse.dto.CreateOrderDto;
import com.tw.darkhorse.common.exception.NoMoreSeatException;
import com.tw.darkhorse.entity.TicketOrderEntity;
import org.junit.jupiter.api.Test;
import org.junit.jupiter.api.extension.ExtendWith;
import org.mockito.InjectMocks;
import org.mockito.Mock;
import org.mockito.junit.jupiter.MockitoExtension;

import static org.junit.jupiter.api.Assertions.*;
import static org.mockito.Mockito.*;

@ExtendWith(MockitoExtension.class)
public class OrderServiceTest {

    @InjectMocks
    private OrderServiceImpl orderService;

    @Mock
    private TicketOrderRepository orderRepository;

    @Mock
    private PriceSeatManagerClient priceSeatManagerClient;

    @Test
    public void testCreateOrderWithValidData() {
        // setup
        CreateOrderDto createOrderDto = new CreateOrderDto();
        // populate createOrderDto with valid data

        when(priceSeatManagerClient.reserveSeat(any())).thenReturn(true);
        when(orderRepository.save(any(TicketOrderEntity.class))).thenReturn(new TicketOrderEntity());

        // execute
        Order order = orderService.createOrder(createOrderDto);

        // verify
        assertNotNull(order);
    }

    @Test
    public void testCreateOrderWithInvalidData() {
        // setup
        CreateOrderDto createOrderDto = new CreateOrderDto();
        // populate createOrderDto with invalid data

        // execute and verify
        assertThrows(Exception.class, () -> orderService.createOrder(createOrderDto));
    }

    @Test
    public void testCreateOrderWithNoMoreSeats() {
        // setup
        CreateOrderDto createOrderDto = new CreateOrderDto();
        // populate createOrderDto with valid data

        when(priceSeatManagerClient.reserveSeat(any())).thenReturn(false);

        // execute and verify
        assertThrows(NoMoreSeatException.class, () -> orderService.createOrder(createOrderDto));
    }

    @Test
    public void testCreateOrderWithEmptyPassengerList() {
        // setup
        CreateOrderDto createOrderDto = new CreateOrderDto();
        // populate createOrderDto with valid data but empty passenger list

        // execute and verify
        assertThrows(Exception.class, () -> orderService.createOrder(createOrderDto));
    }

    @Test
    public void testCreateOrderWithNullCreateOrderDto() {
        // execute and verify
        assertThrows(NullPointerException.class, () -> orderService.createOrder(null));
    }

    @Test
    public void testCreateOrderWithDatabaseError() {
        // setup
        CreateOrderDto createOrderDto = new CreateOrderDto();
        // populate createOrderDto with valid data

        when(priceSeatManagerClient.reserveSeat(any())).thenReturn(true);
        when(orderRepository.save(any(TicketOrderEntity.class))).thenThrow(new RuntimeException());

        // execute and verify
        assertThrows(Exception.class, () -> orderService.createOrder(createOrderDto));
    }

    @Test
    public void testTransferToOrderEntityWithValidData() {
        // Given
        CreateOrderDto createOrderDto = new CreateOrderDto();
        // TODO: set properties of createOrderDto

        // When
        TicketOrderEntity result = transferToOrderEntity(createOrderDto);

        // Then
        // TODO: assert that result has the same properties as createOrderDto
    }

    @Test
    public void testTransferToOrderEntityWithNullData() {
        // Given
        CreateOrderDto createOrderDto = null;

        // When
        try {
            TicketOrderEntity result = transferToOrderEntity(createOrderDto);
            // Then
            // TODO: assert that an exception was thrown or result is a default TicketOrderEntity
        }
    }

    @Test
    public void testTransferToOrderEntityWithIncompleteData() {
        // Given
        CreateOrderDto createOrderDto = new CreateOrderDto();
        // TODO: set some properties of createOrderDto

        // When
        TicketOrderEntity result = transferToOrderEntity(createOrderDto);

        // Then
        // TODO: assert that result has default values for missing fields
    }

    @Test
    public void testTransferToOrderEntityWithInvalidData() {
        // Given
        CreateOrderDto createOrderDto = new CreateOrderDto();
        // TODO: set invalid properties of createOrderDto

        // When
        try {
            TicketOrderEntity result = transferToOrderEntity(createOrderDto);
            // Then
            // TODO: assert that an exception was thrown
        }
    }

    @Test
    public void testCancelOrderWithExistingOrder() {
        // Given an existing order
        Long orderId = 1L;
        Order order = new Order();
        order.setId(orderId);
        when(orderRepository.findById(orderId)).thenReturn(Optional.of(order));

        // When cancelOrder is called
        orderService.cancelOrder(orderId);

        // Then verify that the seats are released, a new TicketOrderEventEntity is saved with the status USER_CANCELLED, and a message with the order details and the new status is published.
        verify(seatService).releaseSeats(order);
        verify(ticketOrderEventRepository).save(any(TicketOrderEventEntity.class));
        verify(messagePublisher).publish(any(OrderCancelledMessage.class));
    }

    @Test
    public void testCancelOrderWithNonExistingOrder() {
        // Given a non-existing order
        Long orderId = 1L;
        when(orderRepository.findById(orderId)).thenReturn(Optional.empty());

        // When cancelOrder is called
        orderService.cancelOrder(orderId);

        // Then verify that the function does nothing.
        verifyNoInteractions(seatService);
        verifyNoInteractions(ticketOrderEventRepository);
        verifyNoInteractions(messagePublisher);
    }

    @Test
    public void testCancelOrderWithSeatReleaseFailure() {
        // Given an existing order and a failure to release seats
        Long orderId = 1L;
        Order order = new Order();
        order.setId(orderId);
        when(orderRepository.findById(orderId)).thenReturn(Optional.of(order));
        doThrow(new BusinessException("Error releasing seats")).when(seatService).releaseSeats(order);

        // When cancelOrder is called
        try {
            orderService.cancelOrder(orderId);
            fail("Expected BusinessException to be thrown");
        }
    }

    @Test
    public void testPublishWithValidOrderAndStatus() {
        // Given
        TicketOrderEntity ticketOrderEntity = new TicketOrderEntity();
        String status = "valid";
        // When
        publish(ticketOrderEntity, status);
        // Then
        // Verify that the message was sent successfully
    }

    @Test
    public void testPublishWithNullOrder() {
        // Given
        TicketOrderEntity ticketOrderEntity = null;
        String status = "valid";
        // When
        try {
            publish(ticketOrderEntity, status);
            fail("Expected NullPointerException to be thrown");
        }
    }

    @Test
    public void testPublishWithNullStatus() {
        // Given
        TicketOrderEntity ticketOrderEntity = new TicketOrderEntity();
        String status = null;
        // When
        publish(ticketOrderEntity, status);
        // Then
        // Verify that the status in the sent message is null
    }

    @Test
    public void testPublishWithEmptyStatus() {
        // Given
        TicketOrderEntity ticketOrderEntity = new TicketOrderEntity();
        String status = "";
        // When
        publish(ticketOrderEntity, status);
        // Then
        // Verify that the status in the sent message is empty
    }

    @Test
    public void testPublishWithOrderHavingNoPassengers() {
        // Given
        TicketOrderEntity ticketOrderEntity = new TicketOrderEntity();
        // No passengers added to the order
        String status = "valid";
        // When
        publish(ticketOrderEntity, status);
        // Then
        // Verify that the passenger list in the sent message is empty
    }

    @Test
    public void testGetOrdersWithValidUserId() {
        // Given a valid userId
        Long userId = 1L;
        // And a list of TicketOrderEntity objects associated with this userId
        List<TicketOrderEntity> ticketOrderEntityList = Arrays.asList(new TicketOrderEntity(), new TicketOrderEntity());
        // When getOrders is called with this userId
        when(orderRepository.findByUserId(userId)).thenReturn(ticketOrderEntityList);
        // Then a list of Order objects should be returned
        List<Order> expected = ticketOrderEntityList.stream().map(this::transferOrder).collect(Collectors.toList());
        assertEquals(expected, orderService.getOrders(userId));
    }

    @Test
    public void testGetOrdersWithInvalidUserId() {
        // Given a userId that does not exist in the orderRepository
        Long userId = 2L;
        // When getOrders is called with this userId
        when(orderRepository.findByUserId(userId)).thenReturn(Collections.emptyList());
        // Then an empty list should be returned
        assertTrue(orderService.getOrders(userId).isEmpty());
    }

    @Test
    public void testGetOrdersWithNullUserId() {
        // Given a null userId
        Long userId = null;
        // When getOrders is called with this userId
        // Then an IllegalArgumentException should be thrown
        assertThrows(IllegalArgumentException.class, () -> orderService.getOrders(userId));
    }

    @Test
    public void testGetOrdersWithMultipleOrders() {
        // Given a userId that is associated with multiple orders in the orderRepository
        Long userId = 3L;
        // And a list of TicketOrderEntity objects associated with this userId
        List<TicketOrderEntity> ticketOrderEntityList = Arrays.asList(new TicketOrderEntity(), new TicketOrderEntity(), new TicketOrderEntity());
        // When getOrders is called with this userId
        when(orderRepository.findByUserId(userId)).thenReturn(ticketOrderEntityList);
        // Then a list of all Order objects associated with this userId should be returned
        List<Order> expected = ticketOrderEntityList.stream().map(this::transferOrder).collect(Collectors.toList());
        assertEquals(expected, orderService.getOrders(userId));
    }

    @Test
    public void testGetOrdersWithNoOrders() {
        // Given a userId that exists in the orderRepository but is not associated with any orders
        Long userId = 4L;
        // When getOrders is called with this userId
        when(orderRepository.findByUserId(userId)).thenReturn(Collections.emptyList());
        // Then an empty list should be returned
        assertTrue(orderService.getOrders(userId).isEmpty());
    }

    @Test
    public void testGetFlightDetailWithValidFlightNumber() {
        // Given a valid flight number
        String flightNumber = "AA123";
        // When getFlightDetail is called
        FlightDetail result = flightService.getFlightDetail(flightNumber);
        // Then the correct FlightDetail should be returned
        assertNotNull(result);
        assertEquals(flightNumber, result.getFlightNumber());
    }

    @Test
    public void testGetFlightDetailWithInvalidFlightNumber() {
        // Given an invalid flight number
        String flightNumber = "INVALID";
        // When getFlightDetail is called
        FlightDetail result = flightService.getFlightDetail(flightNumber);
        // Then null should be returned or an exception should be thrown
        assertNull(result);
    }

    @Test
    public void testGetFlightDetailWithNullFlightNumber() {
        // Given a null flight number
        String flightNumber = null;
        // When getFlightDetail is called
        FlightDetail result = flightService.getFlightDetail(flightNumber);
        // Then null should be returned or an exception should be thrown
        assertNull(result);
    }

    @Test
    public void testGetFlightDetailWithEmptyFlightNumber() {
        // Given an empty flight number
        String flightNumber = "";
        // When getFlightDetail is called
        FlightDetail result = flightService.getFlightDetail(flightNumber);
        // Then null should be returned or an exception should be thrown
        assertNull(result);
    }

    @Test
    public void testGetFlightDetailWithFlightNumberThatDoesNotExist() {
        // Given a flight number that does not exist in the database
        String flightNumber = "NONEXISTENT";
        // When getFlightDetail is called
        FlightDetail result = flightService.getFlightDetail(flightNumber);
        // Then null should be returned or an exception should be thrown
        assertNull(result);
    }

    @Test
    public void testGetFlightDetailWithFlightNumberThatExistsButNoDetails() {
        // Given a flight number that exists in the database but has no details
        String flightNumber = "NODETAILS";
        // When getFlightDetail is called
        FlightDetail result = flightService.getFlightDetail(flightNumber);
        // Then null should be returned or an exception should be thrown
        assertNull(result);
    }

    @Test
    public void testTransferOrderWithValidTicketOrderEntity() {
        // Given a valid TicketOrderEntity
        TicketOrderEntity ticketOrderEntity = new TicketOrderEntity();
        // TODO: Set properties of ticketOrderEntity

        // When transferOrder is called
        Order result = transferOrder(ticketOrderEntity);

        // Then the result should be an Order with the same basic properties as the TicketOrderEntity
        // and the passengerList and orderEventList properties should be set correctly.
        // TODO: Add assertions to check the properties of result
    }

    @Test
    public void testTransferOrderWithNullTicketOrderEntity() {
        // Given a null TicketOrderEntity
        TicketOrderEntity ticketOrderEntity = null;

        // When transferOrder is called
        // Then an appropriate exception should be thrown or a default Order object should be returned
        // TODO: Add code to call transferOrder and check the result
    }

    @Test
    public void testTransferOrderWithEmptyPassengerList() {
        // Given a TicketOrderEntity with an empty passenger list
        TicketOrderEntity ticketOrderEntity = new TicketOrderEntity();
        // TODO: Set properties of ticketOrderEntity

        // When transferOrder is called
        Order result = transferOrder(ticketOrderEntity);

        // Then the result should be an Order with an empty passengerList property
        // TODO: Add assertions to check the properties of result
    }

    @Test
    public void testTransferOrderWithEmptyOrderEventList() {
        // Given a TicketOrderEntity with an empty order event list
        TicketOrderEntity ticketOrderEntity = new TicketOrderEntity();
        // TODO: Set properties of ticketOrderEntity

        // When transferOrder is called
        Order result = transferOrder(ticketOrderEntity);

        // Then the result should be an Order with an empty orderEventList property
        // TODO: Add assertions to check the properties of result
    }

    @Test
    public void testTransferOrderWithMultiplePassengersAndEvents() {
        // Given a TicketOrderEntity with multiple passengers and events
        TicketOrderEntity ticketOrderEntity = new TicketOrderEntity();
        // TODO: Set properties of ticketOrderEntity

        // When transferOrder is called
        Order result = transferOrder(ticketOrderEntity);

        // Then the result should be an Order with the correct passengerList and orderEventList properties
        // TODO: Add assertions to check the properties of result
    }
}
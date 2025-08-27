from src.schema import TestCases
from src.utils.output_utils import (
    extract_content_with_function_calling,
    extract_test_from_content,
)


def test_extract_content_with_function_calling():
    functions = [
        {
            "name": "get_test_cases",
            "description": "get test cases for a given code",
            "parameters": TestCases.schema_json(),
        },
    ]
    content = """
    [{\n  "name":"testCreateOrder_Success",\n  "description": "Test the createOrder function with valid CreateOrderDto input and successful seat reservation. The function should return a valid Order object and no exception should be thrown."\n},\n{\n  "name":"testCreateOrder_NoMoreSeatException",\n  "description": "Test the createOrder function with valid CreateOrderDto input but the seat reservation fails. The function should throw a NoMoreSeatException."\n},\n{\n  "name":"testCreateOrder_NullCreateOrderDto",\n  "description": "Test the createOrder function with null CreateOrderDto input. The function should throw an IllegalArgumentException or a NullPointerException."\n},\n{\n  "name":"testCreateOrder_EmptyPassengerDtoList",\n  "description": "Test the createOrder function with CreateOrderDto input that has an empty passengerDtoList. The function should throw an IllegalArgumentException or a custom exception indicating that at least one passenger is required for an order."\n},\n{\n  "name":"testCreateOrder_SaveOrderFailure",\n  "description": "Test the createOrder function where saving the order to the repository fails. The function should throw a custom exception indicating that the order could not be saved."\n}]
    """
    res = extract_content_with_function_calling(
        functions, content, target_field="cases"
    )
    print(res)


def test_extract_test_from_content():
    code = """
    public class TestGetOrders {

    @InjectMocks
    private YourClass yourClass;

    @Mock
    private OrderRepository orderRepository;

    @Test
    public void testGetOrders_ValidUserId() {
        // Arrange
        Long userId = 123L;
        List<TicketOrderEntity> ticketOrderEntityList = new ArrayList<>();
        ticketOrderEntityList.add(new TicketOrderEntity());
        when(orderRepository.findByUserId(userId)).thenReturn(ticketOrderEntityList);

        // Act
        List<Order> result = yourClass.getOrders(userId);

        // Assert
        assertEquals(ticketOrderEntityList.size(), result.size());
        // Add more assertions if needed
    }

    @Test
    public void testGetOrders_InvalidUserId() {
        // Arrange
        Long userId = -1L;
        when(orderRepository.findByUserId(userId)).thenReturn(new ArrayList<>());

        // Act
        List<Order> result = yourClass.getOrders(userId);

        // Assert
        assertEquals(0, result.size());
        // Add more assertions if needed
    }

    @Test
    public void testGetOrders_NoOrdersFound() {
        // Arrange
        Long userId = 123L;
        when(orderRepository.findByUserId(userId)).thenReturn(new ArrayList<>());

        // Act
        List<Order> result = yourClass.getOrders(userId);

        // Assert
        assertEquals(0, result.size());
        // Add more assertions if needed
    }

    @Test
    public void testGetOrders_MultipleOrdersFound() {
        // Arrange
        Long userId = 123L;
        List<TicketOrderEntity> ticketOrderEntityList = new ArrayList<>();
        ticketOrderEntityList.add(new TicketOrderEntity());
        ticketOrderEntityList.add(new TicketOrderEntity());
        when(orderRepository.findByUserId(userId)).thenReturn(ticketOrderEntityList);

        // Act
        List<Order> result = yourClass.getOrders(userId);

        // Assert
        assertEquals(ticketOrderEntityList.size(), result.size());
        // Add more assertions if needed
    }

    @Test
    public void testGetOrders_DatabaseError() {
        // Arrange
        Long userId = 123L;
        when(orderRepository.findByUserId(userId)).thenThrow(new RuntimeException("Database error"));

        // Act
        List<Order> result = yourClass.getOrders(userId);

        // Assert
        assertEquals(0, result.size());
        // Add more assertions if needed
    }

    @Test
    public void testGetOrders_PerformanceTesting() {
        // Arrange
        Long userId = 123L;
        List<TicketOrderEntity> ticketOrderEntityList = new ArrayList<>();
        // Add a large number of orders to the list
        for (int i = 0; i < 1000000; i++) {
            ticketOrderEntityList.add(new TicketOrderEntity());
        }
        when(orderRepository.findByUserId(userId)).thenReturn(ticketOrderEntityList);

        // Act
        List<Order> result = yourClass.getOrders(userId);

        // Assert
        assertEquals(ticketOrderEntityList.size(), result.size());
        // Add more assertions if needed
    }
}
    """
    res = extract_test_from_content(code)
    print(res)

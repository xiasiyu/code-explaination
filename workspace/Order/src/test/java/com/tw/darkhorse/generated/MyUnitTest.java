import com.tw.darkhorse.dto.CreateOrderDto;
import com.tw.darkhorse.dto.Order;
import com.tw.darkhorse.service.OrderService;
import org.junit.jupiter.api.BeforeEach;
import org.junit.jupiter.api.Test;
import org.mockito.InjectMocks;
import org.mockito.Mock;
import org.mockito.MockitoAnnotations;
import org.springframework.http.ResponseEntity;

import static org.junit.jupiter.api.Assertions.*;
import static org.mockito.Mockito.*;

public class MyUnitTest {

    @Mock
    private OrderService orderService;

    @BeforeEach
    public void setup() {
        MockitoAnnotations.initMocks(this);
    }

    @Test
    public void testCreateOrder() {
        // Arrange
        CreateOrderDto createOrderDto = new CreateOrderDto();
        Order order = new Order();
        when(orderService.createOrder(createOrderDto)).thenReturn(order);

        // Act
        Order response = orderService.createOrder(createOrderDto);

        // Assert
        assertNotNull(response);
        assertEquals(order, response);
    }
}
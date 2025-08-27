import com.tw.darkhorse.integration.mq.OrderEventSender;
import com.tw.darkhorse.service.impl.AmqpMessageServiceImpl;
import org.junit.jupiter.api.Test;
import org.mockito.Mockito;

public class AmqpMessageServiceImplTest {

    private final OrderEventSender orderEventSender = Mockito.mock(OrderEventSender.class);
    private final AmqpMessageServiceImpl amqpMessageService = new AmqpMessageServiceImpl(orderEventSender);

    @Test
    public void testSendMsgWithValidEventJson() {
        String eventJson = "{\"key\":\"value\"}";
        amqpMessageService.sendMsg(eventJson);
        Mockito.verify(orderEventSender).sendMessage(eventJson);
    }

    @Test
    public void testSendMsgWithEmptyEventJson() {
        String eventJson = "";
        amqpMessageService.sendMsg(eventJson);
        Mockito.verify(orderEventSender).sendMessage(eventJson);
    }

    @Test
    public void testSendMsgWithNullEventJson() {
        amqpMessageService.sendMsg(null);
        Mockito.verify(orderEventSender, Mockito.never()).sendMessage(null);
    }

    @Test
    public void testSendMsgWithInvalidEventJson() {
        String eventJson = "not a json";
        amqpMessageService.sendMsg(eventJson);
        Mockito.verify(orderEventSender).sendMessage(eventJson);
    }
}
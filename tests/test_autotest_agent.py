import time

from src.agent.autotest_agent import AutotestAgent
from src.config import CONFIG
from src.prompts.generate_java_code import GENERATE_TEST_CASE_CONTENT_PROMPT
from src.schema import ProgramFile
from src.utils.code_utils import write_file, merge_and_save
from src.utils.output_utils import extract_test_from_content


def test_explain():
    start = time.time()
    agent = AutotestAgent()
    file = "../workspace/Order/src/main/java/com/tw/darkhorse/service/impl/OrderServiceImpl.java"
    code = open(file, "r", encoding="utf-8").read()

    program_file = ProgramFile(
        filename="OrderServiceImpl.java", path=file, language="java", file_content=""
    )
    functions = program_file.load_functions()
    for index, func in enumerate(functions):
        function_name = func.function_name
        function_ast = func.structured()
        description = agent.explain(code, function_name)
        print(description)
        print(function_ast)
        test_cases = agent.generate_case(str(function_ast), description)
        print(test_cases)
        if index == 0:
            test_code = agent.generate_code(test_cases, code, function_name)
            print(test_code)
            write_file(
                "../workspace/Order/src/test/java/com/tw/darkhorse/generated/OrderServiceImplTest.java",
                test_code["code"],
            )
        else:
            test_code = agent.generate_code(
                test_cases, str(function_ast), function_name, is_increment=True
            )
            tests = extract_test_from_content(test_code["code"])
            print(test_code)
            merge_and_save(
                "../workspace/Order/src/test/java/com/tw/darkhorse/generated/OrderServiceImplTest.java",
                "\n\n".join(tests),
            )
    end = time.time()
    print(f"Time cost: {end - start} seconds")
    print(f"cost is {CONFIG.total_cost}")


def test_prompt_construct():
    code = """
    {"annotations": ["Override"], "returnType": "Order", "name": "createOrder", "parameters": [{"annotations": [], "type": "CreateOrderDto", "name": "createOrderDto"}], "body": ["ReserveSeatRequest reserveSeatRequest = ClassCreator(arguments=[MethodInvocation(arguments=[], member=getFlight, postfix_operators=[], prefix_operators=[], qualifier=createOrderDto, selectors=[], type_arguments=None), MethodInvocation(arguments=[], member=getClassType, postfix_operators=[], prefix_operators=[], qualifier=createOrderDto, selectors=[], type_arguments=None), MethodInvocation(arguments=[], member=getPassengerDtoList, postfix_operators=[], prefix_operators=[], qualifier=createOrderDto, selectors=[MethodInvocation(arguments=[], member=size, postfix_operators=None, prefix_operators=None, qualifier=None, selectors=None, type_arguments=None)], type_arguments=None)], body=None, constructor_type_arguments=None, postfix_operators=[], prefix_operators=[], qualifier=None, selectors=[], type=ReferenceType(arguments=None, dimensions=None, name=ReserveSeatRequest, sub_type=None))", "boolean reserveSuccess = MethodInvocation(arguments=[MemberReference(member=reserveSeatRequest, postfix_operators=[], prefix_operators=[], qualifier=, selectors=[])], member=reserveSeat, postfix_operators=[], prefix_operators=[], qualifier=priceSeatManagerClient, selectors=[], type_arguments=None)", "TicketOrderEntity ticketOrderEntity = MethodInvocation(arguments=[MemberReference(member=createOrderDto, postfix_operators=[], prefix_operators=[], qualifier=, selectors=[])], member=transferToOrderEntity, postfix_operators=[], prefix_operators=[], qualifier=, selectors=[], type_arguments=None)", "List passengerEntities = MethodInvocation(arguments=[], member=getPassengerDtoList, postfix_operators=[], prefix_operators=[], qualifier=createOrderDto, selectors=[MethodInvocation(arguments=[], member=stream, postfix_operators=None, prefix_operators=None, qualifier=None, selectors=None, type_arguments=None), MethodInvocation(arguments=[LambdaExpression(body=[LocalVariableDeclaration(annotations=[], declarators=[VariableDeclarator(dimensions=[], initializer=ClassCreator(arguments=[], body=None, constructor_type_arguments=None, postfix_operators=[], prefix_operators=[], qualifier=None, selectors=[], type=ReferenceType(arguments=None, dimensions=None, name=PassengerEntity, sub_type=None)), name=passengerEntity)], modifiers=set(), type=ReferenceType(arguments=None, dimensions=[], name=PassengerEntity, sub_type=None)), StatementExpression(expression=MethodInvocation(arguments=[MemberReference(member=passenger, postfix_operators=[], prefix_operators=[], qualifier=, selectors=[]), MemberReference(member=passengerEntity, postfix_operators=[], prefix_operators=[], qualifier=, selectors=[])], member=copyProperties, postfix_operators=[], prefix_operators=[], qualifier=BeanUtils, selectors=[], type_arguments=None), label=None), StatementExpression(expression=MethodInvocation(arguments=[MemberReference(member=ticketOrderEntity, postfix_operators=[], prefix_operators=[], qualifier=, selectors=[])], member=setOrder, postfix_operators=[], prefix_operators=[], qualifier=passengerEntity, selectors=[], type_arguments=None), label=None), ReturnStatement(expression=MemberReference(member=passengerEntity, postfix_operators=[], prefix_operators=[], qualifier=, selectors=[]), label=None)], parameters=[MemberReference(member=passenger, postfix_operators=[], prefix_operators=[], qualifier=, selectors=[])])], member=map, postfix_operators=None, prefix_operators=None, qualifier=None, selectors=None, type_arguments=None), MethodInvocation(arguments=[MethodInvocation(arguments=[], member=toList, postfix_operators=[], prefix_operators=[], qualifier=Collectors, selectors=[], type_arguments=None)], member=collect, postfix_operators=None, prefix_operators=None, qualifier=None, selectors=None, type_arguments=None)], type_arguments=None)", "TicketOrderEventEntity ticketOrderEventEntity = MethodInvocation(arguments=[], member=builder, postfix_operators=[], prefix_operators=[], qualifier=TicketOrderEventEntity, selectors=[MethodInvocation(arguments=[MethodInvocation(arguments=[], member=name, postfix_operators=[], prefix_operators=[], qualifier=OrderStatusEnum.CREATED, selectors=[], type_arguments=None)], member=status, postfix_operators=None, prefix_operators=None, qualifier=None, selectors=None, type_arguments=None), MethodInvocation(arguments=[], member=build, postfix_operators=None, prefix_operators=None, qualifier=None, selectors=None, type_arguments=None)], type_arguments=None)", "MethodInvocation(arguments=[MemberReference(member=ticketOrderEntity, postfix_operators=[], prefix_operators=[], qualifier=, selectors=[])], member=setOrder, postfix_operators=[], prefix_operators=[], qualifier=ticketOrderEventEntity, selectors=[], type_arguments=None)", "MethodInvocation(arguments=[MemberReference(member=passengerEntities, postfix_operators=[], prefix_operators=[], qualifier=, selectors=[])], member=setPassengers, postfix_operators=[], prefix_operators=[], qualifier=ticketOrderEntity, selectors=[], type_arguments=None)", "MethodInvocation(arguments=[MethodInvocation(arguments=[MemberReference(member=ticketOrderEventEntity, postfix_operators=[], prefix_operators=[], qualifier=, selectors=[])], member=singletonList, postfix_operators=[], prefix_operators=[], qualifier=Collections, selectors=[], type_arguments=None)], member=setEvents, postfix_operators=[], prefix_operators=[], qualifier=ticketOrderEntity, selectors=[], type_arguments=None)", "MethodInvocation(arguments=[MemberReference(member=ticketOrderEntity, postfix_operators=[], prefix_operators=[], qualifier=, selectors=[])], member=save, postfix_operators=[], prefix_operators=[], qualifier=orderRepository, selectors=[], type_arguments=None)", "return MethodInvocation(arguments=[MemberReference(member=ticketOrderEntity, postfix_operators=[], prefix_operators=[], qualifier=, selectors=[])], member=transferOrder, postfix_operators=[], prefix_operators=[], qualifier=, selectors=[], type_arguments=None)"]}
    """
    description = """
    The `createOrder` function in the `OrderServiceImpl` class is responsible for creating a new order. It takes a `CreateOrderDto` object as an argument, which contains details about the order such as the flight, class type, and passenger details.

The function first attempts to reserve a seat by making a call to the `reserveSeat` method of the `priceSeatManagerClient` object. If the reservation is unsuccessful, it throws a `NoMoreSeatException`.

If the reservation is successful, it then transforms the `CreateOrderDto` object into a `TicketOrderEntity` object using the `transferToOrderEntity` method. It also transforms each passenger DTO in the `CreateOrderDto` object into a `PassengerEntity` object and associates it with the `TicketOrderEntity` object.

Next, it creates a `TicketOrderEventEntity` object with a status of "CREATED" and associates it with the `TicketOrderEntity` object. It then saves the `TicketOrderEntity` object to the database using the `orderRepository`.

Finally, it returns a `Order` object, which is a transformed version of the `TicketOrderEntity` object, using the `transferOrder` method.
    """
    prompt = GENERATE_TEST_CASE_CONTENT_PROMPT.format(
        code=code, description=description
    )
    assert prompt

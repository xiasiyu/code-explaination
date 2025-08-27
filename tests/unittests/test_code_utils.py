from src.utils.code_utils import merge_code


def test_merge_code():
    previous = """
    public class Test {
        @Test
        public void test() {
        try {
            }
        }
    }
    """

    current = """
    @Test
    public void test1() {
    try {
        }
    }

      @Test
    public void test2() {
    try {
        }
    }

    """

    expected = """
    public class Test {
        public static void main(String[] args) {
            System.out.println("Hello world!");
        }


        @Test
        public void test() {
        try {
            }
        }
    }

    """

    print(merge_code(previous, current))

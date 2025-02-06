import org.w3c.dom.Node;

import java.util.ArrayList;
import java.util.List;

public class functions {
    private long num;
    private List<Long> found = new ArrayList<Long>();

    public functions(long num) {
        this.num = num;
        problem();
    }

    public void setNum(long num) {
        this.num = num;
    }

    public long getNum() {
        return num;
    }

    public void problem() {
        long temp = num;
        while (temp > 1) {
            if (temp % 2 == 0) {
                temp /= 2;
            } else if (found.contains(temp)) {
                System.out.println("Found");
                temp = 1;
                break;
            } else {
                temp = (temp * 3) + 1;
            }
            System.out.println(temp);
            found.add(temp);
        }
        setNum(getNum() + 1);
        problem();
    }
}

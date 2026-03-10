module tb;
    logic clk;
    logic out;

    top dut (.clk(clk), .out(out));

    initial clk = 0;
    always #5 clk = ~clk;

    initial begin
        #20;
        $display("out = %b", out);
        $finish;
    end
endmodule

module top (
    input  logic clk,
    output logic out
);
    always_ff @(posedge clk)
        out <= ~out;
endmodule

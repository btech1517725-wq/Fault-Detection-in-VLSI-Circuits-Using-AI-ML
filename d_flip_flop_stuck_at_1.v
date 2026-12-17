module d_flip_flop_stuck_at_1(
    input D,
    input CLK,
    input RESET,
    output reg Q
);

always @(posedge CLK or posedge RESET)
begin
    if (RESET)
        Q <= 1'b1;
    else
        Q <= 1'b1;
end

endmodule

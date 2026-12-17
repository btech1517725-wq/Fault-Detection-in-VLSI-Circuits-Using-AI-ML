module d_flip_flop_stuck_at_0(
    input D,
    input CLK,
    input RESET,
    output reg Q
);

always @(posedge CLK or posedge RESET)
begin
    if (RESET)
        Q <= 1'b0;
    else
        Q <= 1'b0;
end

endmodule

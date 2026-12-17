module d_flip_flop_tb;

reg D, CLK, RESET;
wire Q;

d_flip_flop uut (
    .D(D),
    .CLK(CLK),
    .RESET(RESET),
    .Q(Q)
);

always #5 CLK = ~CLK;

initial begin

    CLK = 0;
    RESET = 1;
    D = 0;

    #10 RESET = 0;

    D = 1; #10;
    D = 0; #10;
    D = 1; #10;

    $finish;

end

initial begin
    $monitor("CLK=%b D=%b RESET=%b Q=%b",
              CLK, D, RESET, Q);
end

endmodule

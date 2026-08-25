function s = signalprobs(varargin)

si = length(varargin);

if (si == 1)

    s = spNOT(varargin{:});

elseif (si == 2)

    sp2AND(varargin{:});
    sp2OR(varargin{:});
    sp2XOR(varargin{:});
    sp2NAND(varargin{:});
    sp2NOR(varargin{:});

elseif (si == 3)

    sp3AND(varargin{:});
    sp3OR(varargin{:});
    sp3XOR(varargin{:});
    sp3NAND(varargin{:});
    sp3NOR(varargin{:});

else

    spAND(varargin{:});
    spOR(varargin{:});
    spXOR(varargin{:});
    spNAND(varargin{:});
    spNOR(varargin{:});

endif

endfunction


function s = sp2AND(varargin)
    printf("AND Gate for 2 input probabilities (%f %f):\n", ...
        varargin{1}, varargin{2});

    s = varargin{1} * varargin{2}
    esw = 2 * s * (1 - s)
endfunction


function s = sp2OR(varargin)
    printf("OR Gate for 2 input probabilities (%f %f):\n", ...
        varargin{1}, varargin{2});

    s = 1 - (1-varargin{1}) * (1-varargin{2})
    esw = 2 * s * (1 - s)
endfunction


function s = sp2XOR(varargin)
    printf("XOR Gate for 2 input probabilities (%f %f):\n", ...
        varargin{1}, varargin{2});

    s = varargin{2} * (1-varargin{1}) + ...
        varargin{1} * (1-varargin{2})

    esw = 2 * s * (1 - s)
endfunction


function s = sp2NAND(varargin)
    printf("NAND Gate for 2 input probabilities (%f %f):\n", ...
        varargin{1}, varargin{2});

    s = 1 - (varargin{1} * varargin{2})
    esw = 2 * s * (1 - s)
endfunction


function s = sp2NOR(varargin)
    printf("NOR Gate for 2 input probabilities (%f %f):\n", ...
        varargin{1}, varargin{2});

    s = (1-varargin{1}) * (1-varargin{2})
    esw = 2 * s * (1 - s)
endfunction


function s = sp3AND(varargin)
    printf("AND Gate for 3 input probabilities (%f %f %f):\n", ...
        varargin{1}, varargin{2}, varargin{3});

    s = varargin{1} * varargin{2} * varargin{3}
    esw = 2 * s * (1 - s)
endfunction


function s = sp3OR(varargin)
    printf("OR Gate for 3 input probabilities (%f %f %f):\n", ...
        varargin{1}, varargin{2}, varargin{3});

    s = 1 - ((1-varargin{1}) * ...
             (1-varargin{2}) * ...
             (1-varargin{3}))

    esw = 2 * s * (1 - s)
endfunction


function s = sp3XOR(varargin)
    printf("XOR Gate for 3 input probabilities (%f %f %f):\n", ...
        varargin{1}, varargin{2}, varargin{3});

    s = varargin{3}*(1-varargin{1})*(1-varargin{2}) + ...
        varargin{2}*(1-varargin{1})*(1-varargin{3}) + ...
        varargin{1}*(1-varargin{2})*(1-varargin{3}) + ...
        varargin{1}*varargin{2}*varargin{3}

    esw = 2 * s * (1 - s)
endfunction


function s = sp3NAND(varargin)
    printf("NAND Gate for 3 input probabilities (%f %f %f):\n", ...
        varargin{1}, varargin{2}, varargin{3});

    s = 1 - (varargin{1} * varargin{2} * varargin{3})
    esw = 2 * s * (1 - s)
endfunction


function s = sp3NOR(varargin)
    printf("NOR Gate for 3 input probabilities (%f %f %f):\n", ...
        varargin{1}, varargin{2}, varargin{3});

    s = (1-varargin{1}) * ...
        (1-varargin{2}) * ...
        (1-varargin{3})

    esw = 2 * s * (1 - s)
endfunction


function s = spAND(varargin)
    s = 1;

    for i = 1:length(varargin)
        s = s * varargin{i};
    endfor

    printf("AND Gate for N input probabilities:\n");
    s
    esw = 2 * s * (1 - s)
endfunction


function s = spOR(varargin)
    temp = 1;

    for i = 1:length(varargin)
        temp = temp * (1-varargin{i});
    endfor

    s = 1 - temp;

    printf("OR Gate for N input probabilities:\n");
    s
    esw = 2 * s * (1 - s)
endfunction


function s = spXOR(varargin)
    s = varargin{1};

    for i = 2:length(varargin)
        s = s + varargin{i} - 2*s*varargin{i};
    endfor

    printf("XOR Gate for N input probabilities:\n");
    s
    esw = 2 * s * (1 - s)
endfunction


function s = spNAND(varargin)
    temp = 1;

    for i = 1:length(varargin)
        temp = temp * varargin{i};
    endfor

    s = 1 - temp;

    printf("NAND Gate for N input probabilities:\n");
    s
    esw = 2 * s * (1 - s)
endfunction


function s = spNOR(varargin)
    temp = 1;

    for i = 1:length(varargin)
        temp = temp * (1-varargin{i});
    endfor

    s = temp;

    printf("NOR Gate for N input probabilities:\n");
    s
    esw = 2 * s * (1 - s)
endfunction


function s = spNOT(varargin)
    printf("NOT Gate for input probability (%f):\n", ...
        varargin{1});

    s = 1 - varargin{1}
    esw = 2 * s * (1 - s)
endfunction


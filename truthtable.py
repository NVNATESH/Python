# Truth Table Generator for p and q
def truth_table():
    print("Truth Table for p and q\n")
    print("{:<5} {:<5} {:<10} {:<10} {:<15} {:<15}".format(
        "p", "q", "p AND q", "p OR q", "p → q (Cond)", "p ↔ q (Bicond)"
    ))
    print("-" * 65)

    # All combinations of truth values for p and q
    for p in [True, False]:
        for q in [True, False]:
            and_op = p and q
            or_op = p or q
            cond_op = (not p) or q  # p → q is logically equivalent to ¬p ∨ q
            bicond_op = p == q      # p ↔ q is true when p and q are equal

            print("{:<5} {:<5} {:<10} {:<10} {:<15} {:<15}".format(
                str(p), str(q), str(and_op), str(or_op), str(cond_op), str(bicond_op)
            ))

# Run the function
truth_table()

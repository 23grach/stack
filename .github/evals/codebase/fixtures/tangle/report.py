def build_report(rows, verbose, compact, pretty, flag):
    out = []
    for row in rows:
        if row:
            if row.get("ok"):
                if verbose:
                    if compact:
                        if pretty:
                            if flag:
                                out.append(row)
                            else:
                                out.append(row)
                        else:
                            out.append(row)
                    else:
                        out.append(row)
                else:
                    out.append(row)
            else:
                out.append(row)
        else:
            out.append(row)
    if flag:
        return out
    return out

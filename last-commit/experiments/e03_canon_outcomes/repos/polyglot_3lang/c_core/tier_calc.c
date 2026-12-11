#include <stdio.h>
#include <stdlib.h>
#include <string.h>

#define MAX_CHANGES 64
#define MAX_TIERS 64
#define MAX_LINE 1024

typedef struct {
    long long effective_day;
    long long old_fee;
    long long new_fee;
} PlanChange;

typedef struct {
    long long up_to; /* -1 means unbounded */
    long long unit_price_cents;
} Tier;

static long long round_half_up(long long num, long long den) {
    if (den <= 0) {
        fprintf(stderr, "invalid denominator\n");
        exit(2);
    }
    if (num < 0) {
        return -round_half_up(-num, den);
    }
    long long q = num / den;
    long long r = num % den;
    return q + (r * 2 >= den ? 1 : 0);
}

static long long compute_proration(
    long long total_days,
    long long base_fee,
    const PlanChange *changes,
    int n_changes
) {
    if (total_days <= 0) {
        fprintf(stderr, "total_days must be positive\n");
        exit(2);
    }
    if (n_changes <= 0) {
        return base_fee;
    }
    long long eff = changes[0].effective_day;
    if (eff < 1 || eff > total_days) {
        fprintf(stderr, "effective_day out of range\n");
        exit(2);
    }
    long long old_days = eff - 1;
    long long new_days = total_days - old_days;
    return round_half_up(changes[0].old_fee * old_days, total_days) +
           round_half_up(changes[0].new_fee * new_days, total_days);
}

static long long price_metric(
    const char *model,
    long long quantity,
    const Tier *tiers,
    int n_tiers
) {
    if (strcmp(model, "flat") == 0) {
        if (n_tiers < 1) {
            fprintf(stderr, "flat model missing rate\n");
            exit(2);
        }
        return quantity * tiers[0].unit_price_cents;
    }
    if (strcmp(model, "graduated") == 0) {
        if (n_tiers < 1) {
            fprintf(stderr, "graduated model missing tiers\n");
            exit(2);
        }
        long long remaining = quantity;
        long long total = 0;
        for (int i = 0; i < n_tiers && remaining > 0; i++) {
            long long take;
            if (tiers[i].up_to < 0) {
                take = remaining;
            } else {
                take = remaining < tiers[i].up_to ? remaining : tiers[i].up_to;
            }
            total += take * tiers[i].unit_price_cents;
            remaining -= take;
        }
        return total;
    }
    fprintf(stderr, "unsupported pricing model: %s\n", model);
    exit(2);
}

int main(void) {
    char line[MAX_LINE];
    long long total_days = 30;
    long long base_fee = 0;
    int n_changes = 0;
    PlanChange changes[MAX_CHANGES];
    long long usage_total = 0;
    int saw_prorate = 0;

    while (fgets(line, sizeof(line), stdin) != NULL) {
        char cmd[32];
        if (sscanf(line, "%31s", cmd) != 1) {
            continue;
        }
        if (strcmp(cmd, "END") == 0) {
            break;
        }
        if (strcmp(cmd, "PRORATE") == 0) {
            int expected_changes = 0;
            if (sscanf(line, "PRORATE %lld %lld %d", &total_days, &base_fee, &expected_changes) != 3) {
                fprintf(stderr, "malformed PRORATE line\n");
                return 2;
            }
            if (expected_changes < 0 || expected_changes > MAX_CHANGES) {
                fprintf(stderr, "invalid change count\n");
                return 2;
            }
            n_changes = 0;
            for (int i = 0; i < expected_changes; i++) {
                if (fgets(line, sizeof(line), stdin) == NULL) {
                    fprintf(stderr, "unexpected EOF reading CHANGE\n");
                    return 2;
                }
                if (sscanf(
                        line,
                        "CHANGE %lld %lld %lld",
                        &changes[i].effective_day,
                        &changes[i].old_fee,
                        &changes[i].new_fee
                    ) != 3) {
                    fprintf(stderr, "malformed CHANGE line\n");
                    return 2;
                }
                n_changes++;
            }
            long long sub_cents = compute_proration(total_days, base_fee, changes, n_changes);
            printf("SUBSCRIPTION %lld\n", sub_cents);
            saw_prorate = 1;
            continue;
        }
        if (strcmp(cmd, "METRIC") == 0) {
            char name[128];
            char model[64];
            long long qty = 0;
            int n_tiers = 0;
            if (sscanf(line, "METRIC %127s %63s %lld %d", name, model, &qty, &n_tiers) != 4) {
                fprintf(stderr, "malformed METRIC line\n");
                return 2;
            }
            if (n_tiers < 0 || n_tiers > MAX_TIERS) {
                fprintf(stderr, "invalid tier count\n");
                return 2;
            }
            Tier tiers[MAX_TIERS];
            for (int i = 0; i < n_tiers; i++) {
                if (fgets(line, sizeof(line), stdin) == NULL) {
                    fprintf(stderr, "unexpected EOF reading TIER\n");
                    return 2;
                }
                if (sscanf(line, "TIER %lld %lld", &tiers[i].up_to, &tiers[i].unit_price_cents) != 2) {
                    fprintf(stderr, "malformed TIER line\n");
                    return 2;
                }
            }
            long long amt = price_metric(model, qty, tiers, n_tiers);
            usage_total += amt;
            printf("LINE %s %lld %lld\n", name, qty, amt);
            continue;
        }
        fprintf(stderr, "unknown command: %s\n", cmd);
        return 2;
    }

    if (!saw_prorate) {
        printf("SUBSCRIPTION 0\n");
    }
    printf("USAGE_TOTAL %lld\n", usage_total);
    return 0;
}

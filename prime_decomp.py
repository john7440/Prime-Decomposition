#!/usr/bin/env python
# -*- coding: utf-8 -*-


def is_prime(n):
    """
    This function checks if a number is prime.
    We use an optimisation (6k+1) to determine if a number is prime.
    :param n: the number to check
    :return: True if n is prime, False otherwise.
    """
    # At start, we assume n is prime unless proven otherwise
    result = True

    # Numbers less/equal to 1 are not prime
    if n <= 1:
        result = False

    # 2 and 3 are prime
    elif n <= 3:
        result = True

    # We eliminate multiples of 2 and 3
    elif n % 2 == 0 or n % 3 == 0:
        result = False
    else:
        # Check divisibility using 6k+-1 optimisation
        # We start at i = 5 which is the first number (after 2 and 3) that fits 6k+-1
        # It goes up to (sqrt of n) because a larger factor would have already been checked
        # step by 6 to generate n likes 5,11,17,23,....
        for i in range(5, int(n**0.5) + 1, 6):

            # Then we check if n is divisible by i (which in this case is 6k -1)
            # Or by (i+2) which is 6k + 1
            if n % i == 0 or n % (i + 2) == 0:
                # If one of that condition is true then n is not prime
                result = False
                break
    return result


def eratosthenes(n):
    """
    Generates a list of prime numbers from 1 to n using the sieve of Eratosthenes.
    :param n: the number to generate
    :return: a list of prime numbers
    """
    sieve_of_eratosthenes = [True] * (n + 1)
    sieve_of_eratosthenes[0:2] = [False, False]

    for index in range(2, int(n ** 0.5) + 1):
        if sieve_of_eratosthenes[index]:
            # Here we mark all multiples of index as not prime
            for j in range(index * index, n + 1, index):
                sieve_of_eratosthenes[j] = False

    # We return a list with only indices marked as prime
    return [i for i, is_prime_num in enumerate(sieve_of_eratosthenes) if is_prime_num]


def decomposition_by_prime_number(num):
    """
    This function decomposes a number into its prime numbers.
    :param num: the number to decompose
    """
    factors = []

    for prime in eratosthenes(int(num ** 0.5) + 1):
        while num % prime == 0:
            factors.append(prime)
            num //= prime

            # Early exit if the remainder is prime
            if is_prime(num):
                factors.append(num)
                return factors
    if num > 1:
        factors.append(num)

    return factors


def tests():
    """
    This function tests the decomposition algorithm.
    :return: print out the result of decomposition for each test.
    """
    liste_of_nums_to_test = [926, 6586, 9864, 9864778, 89548557, 337683737]
    for num in liste_of_nums_to_test:
        print(f'\nDecomposition of {num} :')
        print(decomposition_by_prime_number(num))


def main():
    """
    This is our main function.
    It calls the tests() function.
    :return:
    """
    tests()


if __name__ == '__main__':
    main()

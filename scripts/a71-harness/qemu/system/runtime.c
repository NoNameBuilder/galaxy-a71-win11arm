#include <stddef.h>
#include <stdint.h>

#define UART (*(volatile uint32_t *)0x09000000UL)

void
out (
  const char *Text)
{
  while (*Text != '\0') {
    UART = (uint8_t)*Text++;
  }
}

void
out_hex (
  uint64_t Value)
{
  static const char Digits[] = "0123456789abcdef";
  char Buffer[17];
  int  Index;

  for (Index = 15; Index >= 0; Index--) {
    Buffer[Index] = Digits[Value & 0xFu];
    Value >>= 4;
  }
  Buffer[16] = '\0';
  out(Buffer);
}

void
out_dec (
  uint64_t Value)
{
  char Buffer[21];
  int  Index = 20;

  Buffer[Index] = '\0';
  if (Value == 0) {
    out("0");
    return;
  }
  while (Value != 0) {
    Buffer[--Index] = (char)('0' + (Value % 10));
    Value /= 10;
  }
  out(&Buffer[Index]);
}

void *
memset (
  void  *Destination,
  int    Value,
  size_t Length)
{
  uint8_t *Out = (uint8_t *)Destination;

  while (Length-- != 0) {
    *Out++ = (uint8_t)Value;
  }
  return Destination;
}

void *
memcpy (
  void       *Destination,
  const void *Source,
  size_t      Length)
{
  uint8_t       *Out = (uint8_t *)Destination;
  const uint8_t *In = (const uint8_t *)Source;

  while (Length-- != 0) {
    *Out++ = *In++;
  }
  return Destination;
}

void *
memmove (
  void       *Destination,
  const void *Source,
  size_t      Length)
{
  uint8_t       *Out = (uint8_t *)Destination;
  const uint8_t *In = (const uint8_t *)Source;

  if (Out < In) {
    while (Length-- != 0) {
      *Out++ = *In++;
    }
  } else if (Out > In) {
    Out += Length;
    In += Length;
    while (Length-- != 0) {
      *--Out = *--In;
    }
  }
  return Destination;
}

int
memcmp (
  const void *Left,
  const void *Right,
  size_t      Length)
{
  const uint8_t *A = (const uint8_t *)Left;
  const uint8_t *B = (const uint8_t *)Right;

  while (Length-- != 0) {
    if (*A != *B) {
      return (int)*A - (int)*B;
    }
    A++;
    B++;
  }
  return 0;
}

void
__stack_chk_fail (
  void)
{
  out("stack_chk_fail\n");
  for (;;) {
    __asm__ volatile ("wfi");
  }
}

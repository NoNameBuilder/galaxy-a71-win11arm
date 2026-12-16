/* Bit-level TLMM + sec_ts model shared by the QEMU driver harnesses.
 *
 * The model owns the four A71 pin registers and decodes SDA/SCL edges into
 * I2C bytes.  A71Touch.c still performs the start/stop/repeated-start
 * sequence and the real bit-banging; this file only answers like the phone.
 */
#ifndef A71_MODEL_H
#define A71_MODEL_H

#include <stdint.h>

#define M_GPIO6  0x03906000u
#define M_GPIO7  0x03907000u
#define M_GPIO9  0x03909000u
#define M_GPIO56 0x03538000u

#define M_MAX_EVENTS 32
#define M_EVENT_SIZE 16

typedef struct {
  uint32_t Cfg;
  uint32_t Low;
  uint32_t Release;
} M_Pin;

typedef struct {
  uint8_t  address;

  M_Pin    sda;
  M_Pin    scl;
  M_Pin    attention;
  M_Pin    avdd;

  uint32_t cfg[4];
  uint32_t io_extra[4];

  uint8_t  events[M_MAX_EVENTS][M_EVENT_SIZE];
  uint32_t event_count;

  uint8_t  commands[64];
  uint32_t command_count;
  uint8_t  rx[260];
  uint32_t rx_len;
  uint8_t  tx[1024];
  uint32_t tx_len;
  uint32_t tx_pos;

  uint32_t starts;
  uint32_t stops;
  uint32_t nacks;
  uint32_t bytes_in;
  uint32_t bytes_out;
  uint32_t errors;

  int      addressed;
  int      read_dir;
  int      bit;
  int      byte;
  int      pull_low;
  int      first_data;
  int      attention_low;

  int      stall_reads;      /* SCL is held low while this is > 0 */
  int      stall_after;      /* skip this many SCL reads before stalling */
  int      sda_held_low;     /* an external agent holds SDA low */
  int      avdd_on;
  int      prev_scl;
  int      prev_sda;
} M_Model;

void     ModelInit(M_Model *M, uint8_t Address);
void     ModelQueueEvent(M_Model *M, const uint8_t *Event);
void     ModelQueueStatus(M_Model *M, uint8_t Stype, uint8_t Id, uint8_t Data, uint8_t Left);
void     ModelResetPins(M_Model *M);
uint32_t ModelRead(M_Model *M, uintptr_t Address);
void     ModelWrite(M_Model *M, uintptr_t Address, uint32_t Value);
int      ModelCommandSeen(const M_Model *M, uint8_t Command);
void     ModelClearCounters(M_Model *M);

#endif

#!/usr/bin/env python3
# -*- coding: utf-8 -*-
# SPDX-License-Identifier: MIT
# Copyright (c) 2026 VIEIL Thierry

// ============================================================================
// ACQUISITION COLLIMATEUR CYLINDRIQUE MURA (19 DÉTECTEURS X) — ESP32-S3
// ============================================================================
#include <Arduino.h>

// 19 broches GPIO de l'ESP32-S3 reliées aux sorties des comparateurs (voies 0 à 18)
const uint8_t DETECTOR_PINS[19] = {
  1, 2, 4, 5, 6, 7, 8, 9, 10, 11,
  12, 13, 14, 15, 16, 17, 18, 21, 38
};

// Broches du codeur optique angulaire sur l'axe du cylindre
const uint8_t ENCODER_A_PIN = 39; // Impulsions de rotation (ex: 360 ou 610 pas/tour)
const uint8_t ENCODER_Z_PIN = 40; // Top tour (0° exact — jonction du masque MURA)

// Paramètres de la matrice MURA (61 colonnes angulaires x 19 lignes verticales)
const uint16_t NUM_ANGLE_BINS = 61;
const uint16_t ENCODER_PULSES_PER_REV = 360; // À adapter selon ton codeur optique

volatile uint32_t encoderTicks = 0;
volatile uint32_t currentBin = 0;

// Matrice de comptage : [61 angles][19 détecteurs]
volatile uint32_t sinogram[NUM_ANGLE_BINS][19];

// Interruption Top Tour (remet l'angle à 0° exactement à chaque tour)
void IRAM_ATTR onIndexZ() {
  encoderTicks = 0;
  currentBin = 0;
}

// Interruption Pas Angulaire
void IRAM_ATTR onEncoderA() {
  encoderTicks++;
  uint32_t bin = (encoderTicks * NUM_ANGLE_BINS) / ENCODER_PULSES_PER_REV;
  if (bin < NUM_ANGLE_BINS) {
    currentBin = bin;
  }
}

// Interruptions pour chacun des 19 détecteurs (front descendant lors d'un impact X)
template<uint8_t CH>
void IRAM_ATTR onPhotonHit() {
  sinogram[currentBin][CH]++;
}

void setup() {
  Serial.begin(921600);
  memset((void*)sinogram, 0, sizeof(sinogram));

  pinMode(ENCODER_A_PIN, INPUT_PULLUP);
  pinMode(ENCODER_Z_PIN, INPUT_PULLUP);
  attachInterrupt(digitalPinToInterrupt(ENCODER_A_PIN), onEncoderA, RISING);
  attachInterrupt(digitalPinToInterrupt(ENCODER_Z_PIN), onIndexZ, RISING);

  for (uint8_t i = 0; i < 19; i++) {
    pinMode(DETECTOR_PINS[i], INPUT_PULLUP);
  }

  // Attachement des 19 interruptions matérielles
  attachInterrupt(digitalPinToInterrupt(DETECTOR_PINS[0]),  onPhotonHit<0>,  FALLING);
  attachInterrupt(digitalPinToInterrupt(DETECTOR_PINS[1]),  onPhotonHit<1>,  FALLING);
  attachInterrupt(digitalPinToInterrupt(DETECTOR_PINS[2]),  onPhotonHit<2>,  FALLING);
  attachInterrupt(digitalPinToInterrupt(DETECTOR_PINS[3]),  onPhotonHit<3>,  FALLING);
  attachInterrupt(digitalPinToInterrupt(DETECTOR_PINS[4]),  onPhotonHit<4>,  FALLING);
  attachInterrupt(digitalPinToInterrupt(DETECTOR_PINS[5]),  onPhotonHit<5>,  FALLING);
  attachInterrupt(digitalPinToInterrupt(DETECTOR_PINS[6]),  onPhotonHit<6>,  FALLING);
  attachInterrupt(digitalPinToInterrupt(DETECTOR_PINS[7]),  onPhotonHit<7>,  FALLING);
  attachInterrupt(digitalPinToInterrupt(DETECTOR_PINS[8]),  onPhotonHit<8>,  FALLING);
  attachInterrupt(digitalPinToInterrupt(DETECTOR_PINS[9]),  onPhotonHit<9>,  FALLING);
  attachInterrupt(digitalPinToInterrupt(DETECTOR_PINS[10]), onPhotonHit<10>, FALLING);
  attachInterrupt(digitalPinToInterrupt(DETECTOR_PINS[11]), onPhotonHit<11>, FALLING);
  attachInterrupt(digitalPinToInterrupt(DETECTOR_PINS[12]), onPhotonHit<12>, FALLING);
  attachInterrupt(digitalPinToInterrupt(DETECTOR_PINS[13]), onPhotonHit<13>, FALLING);
  attachInterrupt(digitalPinToInterrupt(DETECTOR_PINS[14]), onPhotonHit<14>, FALLING);
  attachInterrupt(digitalPinToInterrupt(DETECTOR_PINS[15]), onPhotonHit<15>, FALLING);
  attachInterrupt(digitalPinToInterrupt(DETECTOR_PINS[16]), onPhotonHit<16>, FALLING);
  attachInterrupt(digitalPinToInterrupt(DETECTOR_PINS[17]), onPhotonHit<17>, FALLING);
  attachInterrupt(digitalPinToInterrupt(DETECTOR_PINS[18]), onPhotonHit<18>, FALLING);
}

void loop() {
  // Envoi de la matrice complète au PC toutes les 2 secondes via USB-Série
  delay(2000);
  Serial.println("START_FRAME");
  for (uint16_t a = 0; a < NUM_ANGLE_BINS; a++) {
    for (uint8_t d = 0; d < 19; d++) {
      Serial.print(sinogram[a][d]);
      if (d < 18) Serial.print(",");
    }
    Serial.println();
  }
  Serial.println("END_FRAME");
}


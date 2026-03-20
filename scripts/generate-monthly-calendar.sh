#!/bin/bash
# Generate monthly calendar tasks in Tribal Flow
# Runs on the 1st of each month via OpenClaw cron
# Uses mcporter to call flow_create_task

set -e

# Get current month/year
MONTH=$(date +%m)
YEAR=$(date +%Y)
MONTH_NAME=$(date +%B)

# Get number of days in current month
LAST_DAY=$(date -v1d -v+1m -v-1d +%d 2>/dev/null || date -d "$YEAR-$MONTH-01 +1 month -1 day" +%d)

echo "📅 Generating calendar for $MONTH_NAME $YEAR ($LAST_DAY days)"

CREATED=0

for DAY in $(seq 1 $LAST_DAY); do
  # Format date
  PADDED_DAY=$(printf "%02d" $DAY)
  DATE="$YEAR-$PADDED_DAY-$PADDED_DAY"
  
  # macOS date: get day of week (1=Mon, 7=Sun)
  DOW=$(date -j -f "%Y-%m-%d" "$YEAR-$MONTH-$PADDED_DAY" +%u 2>/dev/null || date -d "$YEAR-$MONTH-$PADDED_DAY" +%u)
  
  FULL_DATE="$YEAR-$(printf '%02d' $MONTH)-$PADDED_DAY"
  
  # WhatsApp — every day
  mcporter call tribal-flow.flow_create_task \
    title="📱 WhatsApp" \
    description="Toute la journée." \
    priority="moyenne" \
    dueDate="$FULL_DATE" 2>/dev/null && ((CREATED++)) || true

  case $DOW in
    1) # LUNDI
      mcporter call tribal-flow.flow_create_task \
        title="💻 Dev — Features Tribal Ops" \
        description="8h-12h : Session code matin." \
        priority="haute" \
        dueDate="$FULL_DATE" 2>/dev/null && ((CREATED++)) || true
      
      mcporter call tribal-flow.flow_create_task \
        title="🏭 Commandes → Imprimeur → Souka (découpe)" \
        description="14h-17h" \
        priority="haute" \
        dueDate="$FULL_DATE" 2>/dev/null && ((CREATED++)) || true
      
      mcporter call tribal-flow.flow_create_task \
        title="💪 Salle de sport" \
        description="19h30" \
        priority="moyenne" \
        dueDate="$FULL_DATE" 2>/dev/null && ((CREATED++)) || true
      ;;
    2) # MARDI
      mcporter call tribal-flow.flow_create_task \
        title="💻 Dev — Full journée features Tribal Ops" \
        description="8h-18h : Journée 100% dev. Features, refacto, améliorations." \
        priority="haute" \
        dueDate="$FULL_DATE" 2>/dev/null && ((CREATED++)) || true
      ;;
    3) # MERCREDI
      mcporter call tribal-flow.flow_create_task \
        title="📦 Souka — Emballage & finitions" \
        description="8h-12h" \
        priority="haute" \
        dueDate="$FULL_DATE" 2>/dev/null && ((CREATED++)) || true
      
      mcporter call tribal-flow.flow_create_task \
        title="💻 Dev — Code après-midi" \
        description="13h-18h" \
        priority="haute" \
        dueDate="$FULL_DATE" 2>/dev/null && ((CREATED++)) || true
      
      mcporter call tribal-flow.flow_create_task \
        title="💪 Salle de sport" \
        description="19h30" \
        priority="moyenne" \
        dueDate="$FULL_DATE" 2>/dev/null && ((CREATED++)) || true
      ;;
    4) # JEUDI
      mcporter call tribal-flow.flow_create_task \
        title="💻 Dev — Features Tribal Ops" \
        description="8h-12h : Session code matin." \
        priority="haute" \
        dueDate="$FULL_DATE" 2>/dev/null && ((CREATED++)) || true
      
      mcporter call tribal-flow.flow_create_task \
        title="🏭 Commandes → Imprimeur → Souka (découpe)" \
        description="14h-17h" \
        priority="haute" \
        dueDate="$FULL_DATE" 2>/dev/null && ((CREATED++)) || true
      
      mcporter call tribal-flow.flow_create_task \
        title="💪 Salle de sport" \
        description="19h30" \
        priority="moyenne" \
        dueDate="$FULL_DATE" 2>/dev/null && ((CREATED++)) || true
      ;;
    5) # VENDREDI
      mcporter call tribal-flow.flow_create_task \
        title="📦 Souka — Emballage & finitions" \
        description="8h-12h" \
        priority="haute" \
        dueDate="$FULL_DATE" 2>/dev/null && ((CREATED++)) || true
      
      mcporter call tribal-flow.flow_create_task \
        title="💻 Dev / réflexion projet" \
        description="13h-18h : Code léger ou réflexion architecture." \
        priority="moyenne" \
        dueDate="$FULL_DATE" 2>/dev/null && ((CREATED++)) || true
      ;;
    6) # SAMEDI
      mcporter call tribal-flow.flow_create_task \
        title="🎬 YouTube — Tournage + Montage" \
        description="Journée YouTube. IA génère script + miniature + description. Tourner et monter." \
        priority="haute" \
        dueDate="$FULL_DATE" 2>/dev/null && ((CREATED++)) || true
      
      mcporter call tribal-flow.flow_create_task \
        title="🦵 Leg Day — Salle de sport" \
        description="19h30 : Jambes." \
        priority="moyenne" \
        dueDate="$FULL_DATE" 2>/dev/null && ((CREATED++)) || true
      ;;
    7) # DIMANCHE
      mcporter call tribal-flow.flow_create_task \
        title="🎬 YouTube — Publier + Shorts" \
        description="Publier la vidéo de la semaine + découper les shorts. Titre, description, tags optimisés." \
        priority="haute" \
        dueDate="$FULL_DATE" 2>/dev/null && ((CREATED++)) || true
      
      mcporter call tribal-flow.flow_create_task \
        title="🦵 Leg Day — Salle de sport" \
        description="19h30 : Jambes." \
        priority="moyenne" \
        dueDate="$FULL_DATE" 2>/dev/null && ((CREATED++)) || true
      ;;
  esac

  # Last day of month — BILAN
  if [ "$DAY" -eq "$LAST_DAY" ]; then
    mcporter call tribal-flow.flow_create_task \
      title="📊 BILAN $MONTH_NAME $YEAR" \
      description="18h : Review du mois. Chiffre d'affaires, commandes, YouTube, objectifs mois suivant. Tracker progression objectif Dubaï." \
      priority="urgente" \
      dueDate="$FULL_DATE" 2>/dev/null && ((CREATED++)) || true
  fi
done

echo "✅ $CREATED tâches créées pour $MONTH_NAME $YEAR"

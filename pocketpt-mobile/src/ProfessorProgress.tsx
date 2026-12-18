import { useEffect, useState } from 'react';
import { AccessibilityInfo, Animated, AppState, Easing, Image, StyleSheet, View } from 'react-native';
import { generationMessage, type GenerationStage } from './planGeneration';
import { c, Txt } from './ui';
import professorPortrait from '../assets/visuals/professor-pocketpt-v1.png';

export function ProfessorProgress({ stage, goal, review = false }: {
  stage: GenerationStage; goal?: string; review?: boolean;
}) {
  const [motion] = useState(() => new Animated.Value(0));
  const [reduceMotion, setReduceMotion] = useState(true);
  const [foreground, setForeground] = useState(AppState.currentState === 'active');
  useEffect(() => {
    let mounted = true;
    void AccessibilityInfo.isReduceMotionEnabled().then(value => { if (mounted) setReduceMotion(value); }).catch(() => {});
    const preference = AccessibilityInfo.addEventListener('reduceMotionChanged', setReduceMotion);
    const state = AppState.addEventListener('change', value => setForeground(value === 'active'));
    return () => { mounted = false; preference.remove(); state.remove(); };
  }, []);
  useEffect(() => {
    motion.setValue(0);
    if (reduceMotion || !foreground) return;
    const animation = Animated.loop(Animated.sequence([
      Animated.timing(motion, {toValue: 1, duration: 1800, easing: Easing.inOut(Easing.sin), useNativeDriver: true, isInteraction: false}),
      Animated.timing(motion, {toValue: 0, duration: 1800, easing: Easing.inOut(Easing.sin), useNativeDriver: true, isInteraction: false}),
    ]));
    animation.start();
    return () => animation.stop();
  }, [reduceMotion, foreground, motion]);
  return <View style={s.panel} accessibilityLabel="Plan preparation" accessibilityState={{busy: true}}>
    <View style={s.portrait} accessible={false} importantForAccessibility="no-hide-descendants">
      <Animated.View style={[s.halo, { opacity: motion.interpolate({inputRange: [0, 1], outputRange: [0.12, 0.22]}) }]} />
      <Animated.View style={{transform: [{translateY: motion.interpolate({inputRange: [0, 1], outputRange: [2, -4]})},
        {rotate: motion.interpolate({inputRange: [0, 1], outputRange: ['-1deg', '1deg']})}]}}>
        <Image source={professorPortrait} style={s.image} resizeMode="contain" />
      </Animated.View>
    </View>
    <Txt size={13} bold style={s.name}>PROFESSOR POCKETPT</Txt>
    <View accessibilityLiveRegion="polite" style={s.message}>
      <Txt size={19} bold style={s.center}>{generationMessage(stage, goal, review)}</Txt>
    </View>
    <View style={s.dots} accessible={false}>
      {[0, 1, 2].map(index => <Animated.View key={index} style={[s.dot, {
        opacity: reduceMotion ? 0.6 : motion.interpolate({inputRange: [0, 0.5, 1],
          outputRange: index === 1 ? [0.4, 1, 0.4] : index === 0 ? [1, 0.4, 0.4] : [0.4, 0.4, 1]}),
      }]} />)}
    </View>
    <Txt muted size={12} style={s.center}>Keep this screen open. This can take a minute or two.</Txt>
  </View>;
}
const s = StyleSheet.create({
  panel: {alignItems: 'center', padding: 20, gap: 12, backgroundColor: c.card, borderRadius: 22,
    borderWidth: 1, borderColor: c.line, width: '100%'},
  portrait: {height: 184, width: 190, alignItems: 'center', justifyContent: 'center'},
  halo: {position: 'absolute', width: 152, height: 152, borderRadius: 76, backgroundColor: c.lime},
  image: {width: 182, height: 182}, name: {color: c.lime, letterSpacing: 1.1},
  message: {minHeight: 56, justifyContent: 'center', maxWidth: 380}, center: {textAlign: 'center'},
  dots: {flexDirection: 'row', gap: 7, height: 12, alignItems: 'center'},
  dot: {width: 6, height: 6, borderRadius: 3, backgroundColor: c.lime},
});

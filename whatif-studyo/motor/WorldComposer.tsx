// WORLD composer: our own postprocessing chain (replaces @react-three/postprocessing, which renders black with fiber 9 + Remotion).
// items: a list of Passes or Effect groups (Effect[] -> one EffectPass), in order. Renders with useFrame priority 1.
import React, {useEffect, useMemo} from 'react';
import * as THREE from 'three';
import {useFrame, useThree} from '@react-three/fiber';
import {EffectComposer, EffectPass, RenderPass, Pass, Effect} from 'postprocessing';

export const WorldComposer: React.FC<{items: (Pass | Effect[])[]; multisampling?: number}> = ({items, multisampling = 4}) => {
  const {gl, scene, camera, size} = useThree();
  const composer = useMemo(() => {
    const c = new EffectComposer(gl, {frameBufferType: THREE.HalfFloatType, multisampling});
    c.addPass(new RenderPass(scene, camera));
    for (const it of items) {
      if (Array.isArray(it)) { if (it.length) c.addPass(new EffectPass(camera, ...it)); }
      else c.addPass(it);
    }
    return c;
  }, [gl, scene, camera, multisampling, ...items.flat()]);
  useEffect(() => { composer.setSize(size.width, size.height); }, [composer, size.width, size.height]);
  useEffect(() => () => { composer.removeAllPasses(); }, [composer]);
  useFrame(() => { composer.setSize(size.width, size.height, false); composer.render(); }, 1);
  return null;
};
